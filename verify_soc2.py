#!/usr/bin/env python3
"""
Stage: SOC 2 Type II fit verification (re-runnable).

Input : CSV with columns company,domain  (one row per company)
Output: CSV with company, domain, status, evidence_url, excerpt, checked_at_utc, pages_tried

For each domain it probes the usual public places where a company states its own
SOC 2 status (trust center subdomains + security/compliance paths), strips the HTML
to text and looks for an explicit "SOC 2 Type II / Type 2" statement.

status:
  VERIFIED_TYPE_II  explicit Type II statement found on a company-owned page
  SOC2_TYPE_UNCLEAR mentions SOC 2 but not Type II  -> manual review
  NOT_FOUND         no statement on probed pages     -> manual review / exclude
Stdlib only. No API keys. Polite: 1 request at a time, timeout 12s.
Usage: python3 verify_soc2.py input.csv output.csv
"""
import csv, re, sys, ssl, html, time, datetime, urllib.request, urllib.error

PATHS = ["/security", "/trust", "/compliance", "/security-and-compliance", "/legal/security",
         "/soc-2", "/soc2", "/platform/security", "/company/security", "/trust-center", "/"]
SUBDOMAINS = ["trust", "security", "trustcenter"]
TYPE2 = re.compile(r"SOC\s*-?\s*2\s*(?:®)?\s*,?\s*(?:Type\s*(?:II|2)\b|Type-(?:II|2)\b|Type\s*(?:I|1)\s*(?:and|&|/)\s*Type\s*(?:II|2)\b)", re.I)
SOC2 = re.compile(r"SOC\s*-?\s*2", re.I)
UA = {"User-Agent": "Mozilla/5.0 (Macintosh) soc2-verifier/1.0"}

def fetch(url):
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=12, context=ssl.create_default_context()) as r:
            if r.status != 200: return None
            raw = r.read(2_000_000).decode("utf-8", "ignore")
            txt = re.sub(r"(?is)<(script|style|noscript).*?</\1>", " ", raw)
            txt = html.unescape(re.sub(r"(?s)<[^>]+>", " ", txt))
            return re.sub(r"\s+", " ", txt)
    except Exception:
        return None

def excerpt(text, m, width=140):
    s = max(0, m.start() - width); e = min(len(text), m.end() + width)
    return ("…" + text[s:e].strip() + "…")

def candidates(domain):
    d = domain.replace("https://", "").replace("http://", "").strip("/")
    root = d[4:] if d.startswith("www.") else d
    for sub in SUBDOMAINS: yield f"https://{sub}.{root}"
    for p in PATHS: yield f"https://www.{root}{p}"

def verify(company, domain):
    tried, unclear = [], None
    for url in candidates(domain):
        tried.append(url)
        text = fetch(url)
        if not text: continue
        m = TYPE2.search(text)
        if m:
            return dict(status="VERIFIED_TYPE_II", evidence_url=url, excerpt=excerpt(text, m), pages_tried=len(tried))
        m2 = SOC2.search(text)
        if m2 and not unclear:
            unclear = dict(status="SOC2_TYPE_UNCLEAR", evidence_url=url, excerpt=excerpt(text, m2), pages_tried=len(tried))
        time.sleep(0.3)
    return unclear or dict(status="NOT_FOUND", evidence_url="", excerpt="", pages_tried=len(tried))

def main(inp, out):
    rows = list(csv.DictReader(open(inp, newline="", encoding="utf-8")))
    t0 = time.time()
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["company","domain","status","evidence_url","excerpt","checked_at_utc","pages_tried"])
        w.writeheader()
        for r in rows:
            res = verify(r["company"], r["domain"])
            res.update(company=r["company"], domain=r["domain"],
                       checked_at_utc=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M"))
            w.writerow(res); f.flush()
            print(f'{res["status"]:18} {r["company"]:28} {res["evidence_url"]}')
    n = len(rows); dt = time.time() - t0
    print(f"\n{n} companies in {dt:.0f}s ({dt/max(n,1):.1f}s/company). HTTP only: $0 API cost.")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "candidates.csv",
         sys.argv[2] if len(sys.argv) > 2 else "soc2_verified.csv")
