> **Note:** this submission includes names and public LinkedIn profiles of real people (5 contacts). It is published only for this review and will be deleted afterwards — please let me know once the review is done.

# Maildoso case study — Outbound pilot: security-questionnaire automation

> **TL;DR**
> - **Segment:** US SaaS vendors (50–500 employees, SOC 2 Type II) selling to community banks and credit unions. Regulated buyers run vendor due diligence, so security questionnaires are frequent and repetitive.
> - **Accounts & contacts:** 17 verified accounts, prioritised P1–P3; top-5 contacts live-checked on LinkedIn (the check caught 2 of 8 contacts stale).
> - **Prototype:** re-runnable SOC 2 Type II verifier: 54% auto-verified, $0, \~10 s/company.
> - **Messaging & memo:** initial email + follow-up with sourced personalisation; 1-page memo on launch and multi-client delivery.

**Maildoso templates (filled):** [`Candidate_Submission.docx`](Candidate_Submission.docx) (the six sections in their template) · **Submission document (Google Doc, view-only):** https://docs.google.com/document/d/1on6Hj5e5x24cuiVXPJln7Gahh8LnI_dW_ZCRQwVeHrM/view · [`Target_Accounts.xlsx`](Target_Accounts.xlsx) · [`Target_Contacts.xlsx`](Target_Contacts.xlsx) — browser-viewable CSV exports: [`Target_Accounts_export.csv`](Target_Accounts_export.csv) · [`Target_Contacts_export.csv`](Target_Contacts_export.csv)

**Working data files:** [`target_accounts.csv`](target_accounts.csv) (17 accounts) · [`target_contacts.csv`](target_contacts.csv) (top-5 contacts + additional) · [`soc2_verified.csv`](soc2_verified.csv), [`soc2_verified_additions.csv`](soc2_verified_additions.csv), [`soc2_verified_additions2.csv`](soc2_verified_additions2.csv) (script output) · [`verify_soc2.py`](verify_soc2.py) (prototype) · [`candidates.csv`](candidates.csv) (original input)
**Time spent:** see "Submission checklist" at the end. **Unfinished items are marked UNFINISHED.**

---

## 01. Segment Selection & ICP

**Segment:** US B2B SaaS (50–500 employees, SOC 2 Type II publicly stated) **whose customers are community banks and credit unions** — digital banking, lending, fraud/AML, compliance and CX vendors to financial institutions (FIs).

**Why this segment first**
- Their buyers are regulated. Banks and credit unions must run third-party/vendor risk reviews on their tech vendors (US interagency third-party risk guidance; NCUA expectations for CUs). For the vendor, that means a security questionnaire on almost every new deal and often at renewal.
- They sell to many small institutions, not a few large ones. A vendor with hundreds of FI customers gets many questionnaires, each in a slightly different format. That repetition is what the product automates.
- A small team carries the load. At 50–500 employees, questionnaires usually fall on one security lead (or a co-founder or engineer when there's no CISO yet). Several accounts are hiring their first security director right now (Eltropy, interface.ai).
- The offer fits. They already have the inputs the product needs (SOC 2 report, policies, past questionnaires), so a pilot on one past questionnaire costs them little.

**ICP (account):** US HQ · 50–500 employees on LinkedIn · company-owned page stating SOC 2 Type II · sells primarily to banks/CUs · named security/compliance owner.
**Persona:** CISO / Head of Security / VP Information Security / VP Compliance. Where there's no CISO, the person who signs off on the trust center.

**Prioritisation signals (scored in the table)**
1. Size of the FI customer base (a proxy for questionnaire volume).
2. Recent AI product launches. These add AI-governance sections to reviews.
3. Security leadership change or an open security role. This is a timing signal.
4. New-logo momentum with banks/CUs in 2026.
5. A named, reachable security owner.

**Exclusion criteria (applied):**

| Excluded | Reason |
|---|---|
| Kadince, Janusea, Digital Align, Chimney, Vouched | Under 50 employees on LinkedIn (Janusea also acquired by Kinective; Chimney acquired by Array) |
| Fraud.net | 48 employees on LinkedIn (the 51-200 band contradicts the count; rule = employee count) |
| Unit | Banking-as-a-service. Sells to fintechs, not to community FIs (adjacent segment) |
| Geear | HubSpot agency (LinkedIn industry: Advertising Services), not SaaS |
| Apiture | Acquired by CSI (Oct 2025): enterprise parent, different buying process |
| Narmi, Lumin Digital, Zest AI, Nymbus, Finzly, Kasasa, Trellance, Alogent, Inscribe, Sardine | No company-owned public SOC 2 **Type II** statement found (NOT_FOUND / TYPE_UNCLEAR). Manual review queue, not discarded forever |

**Size rule decision:** LinkedIn shows both a size band and a "View all N employees" count, and they often disagree (Geear: 11-50 band, 71 employees). I used the **employee count**, applied consistently.

**Proposed adjustment to the baseline:** keep it. One addition: treat a SOC 2 statement dated more than 24 months ago (Eltropy 2020, DefenseStorm 2019) as *"fit, re-confirm"* rather than as verified. The brief only requires a public statement; a stale one is still a weak signal.

---

## 02. Target Accounts

Full table with all required fields: [`target_accounts.csv`](target_accounts.csv).

| # | P | Company | HQ | LI emp. | SOC 2 Type II evidence | Prioritisation fact (source in CSV) |
|---|---|---|---|---|---|---|
| 1 | P1 | SavvyMoney | Dublin, CA | 100 | trust.savvymoney.com | 1,600+ FIs supported (Oct 2026) |
| 2 | P1 | Ncontracts | Brentwood, TN | 316 | trust.ncontracts.com | Launched Nquiry AI compliance agent (May 2026) |
| 3 | P1 | Baker Hill | Carmel, IN | 198 | bakerhill.com/compliance | 2026 bank wins (Arvest, Beacon Bank); ISO 42001 |
| 4 | P1 | Hummingbird | San Francisco | 138 | trust.hummingbird.co | AI Research & Review Agents (Jun 2026) |
| 5 | P1 | Posh | Boston | 146 | security.posh.ai | 125+ FI clients (Mar 2026) |
| 6 | P2 | interface.ai | CA | 154 | trust.interface.ai | Hiring Director, Security & Privacy Eng.; Nexus launch (Apr 2026) |
| 7 | P2 | Eltropy | Milpitas, CA | 223 | eltropy.com/press/soc-2 (**2020**) | Hiring Director of Information & Data Security (\~Jun 2026) |
| 8 | P2 | DefenseStorm | Alpharetta, GA | 104 | defensestorm.com (**2019**) | New CISO appointed |
| 9 | P2 | Tyfone | Portland, OR | 260 | tyfone.com/security | 5+ CU wins in 2026; ATTUNE acquisition |
| 10 | P2 | Alloy | New York | 279–418 | alloy.com/security | 900+ FI & fintech customers (Jul 2026) |
| 11 | P2 | Unit21 | San Francisco | 124 | unit21.ai/security | New CEO (Apr 2026) |
| 12 | P2 | Glia | New York | 391 | glia.com/security | UNFINISHED |
| 13 | P2 | Quavo | Wilmington, DE | 78–88 | quavo.com | UNFINISHED |
| 14 | P3 | Bankjoy | Royal Oak, MI | 52 | bankjoy.com/security | 85+ client institutions |
| 15 | P3 | Teslar Software | Springdale, AR | 53 | teslarsoftware.com/security | Expanding past 100 staff |
| 16 | P3 | Akoya | Boston | 104 | akoya.com/security | UNFINISHED (bank-owned; weaker fit) |
| 17 | P3 | RiskExec (Asurity) | Washington, DC | 58 (stale) | [riskexec.com news release (2026-01-20, A-LIGN)](https://riskexec.com/news/riskexec-reinforces-bank-grade-security-with-soc-2-type-ii-examination/) | Varo Bank customer (2023) |

**How priority was set:** P1 = large FI customer base **and** a 2026 timing signal (AI launch, security hire, new bank logos). P2 = fits, but one signal is weaker (fintech-heavy mix, near the 500 cap, stale evidence). P3 = at the size floor, a parent-company question, or weak segment fit.

**Re-rank:** Eltropy moved to P2 because its SOC 2 statement is from 2020 (our >24-month rule = "fit, re-confirm"); Hummingbird promoted to P1 over DefenseStorm because its signal is current (AI agents launch, Jun 2026) while DefenseStorm's SOC 2 statement (2019) fails the same rule. After the live contact check, interface.ai moved to P2 ("re-check when hires land": its CTO and security lead are both being hired, so there is no identifiable security owner today) and Posh (current SOC 2 Type II, 125+ FI clients) was promoted to the top 5. The day interface.ai's new CTO or security lead is announced is its best timing trigger.

**Assumptions vs unknowns (also per row in the CSV)**
- *Assumption:* the number of FI customers correlates with questionnaire volume. Not measured; validate on discovery calls.
- *Unknown:* LinkedIn data comes from **public, undated snapshots** (search index), not a live logged-in check. Several counts are visibly stale. Declared as such; live re-check is step 6 of the workflow.
- *Unknown:* whether Ncontracts now exceeds 500 employees after the Venminder acquisition.

---

## 03. Contact Selection

| Company | Name | Title | Source | Why this person | Live check |
|---|---|---|---|---|---|
| SavvyMoney | Michael York | VP, Information Security & DevOps | linkedin.com/in/michaelyork06 · SavvyMoney press release (Aug 2024) | Owns the certifications and the trust center, so owns the answers | CONFIRMED 2026-12-09 |
| Ncontracts | Clay Carter | CISO | linkedin.com/in/donaldclaycarter | CISO at a vendor to 4,000+ FIs | CONFIRMED 2026-12-09 |
| Baker Hill | Tyler Claypool | VP, Information Technology | linkedin.com/in/taclaypool · bakerhill.com/leadership/tyler-claypool | CISO seat vacant. Per the ICP rule, the interim owner is the exec over security: his official bio says he leads IT strategy, cloud operations and cybersecurity initiatives | CONFIRMED 2026-12-09 |
| Hummingbird | Ryan Gerard | Engineer & Acting CISO (co-founder) | linkedin.com/in/ryangerard | Acting CISO in a small team, so likely answers questionnaires himself | CONFIRMED 2026-12-09 |
| Posh | Matt McEachern | Co-founder & CTO | linkedin.com/in/mattmceachern · posh.ai/team/matt-mceachern | No CISO or Head of Security found (Posh is hiring a Security Administrator). Per the ICP rule, the CTO owns the trust center (security.posh.ai) until a security lead exists | CONFIRMED 2026-12-09 |

**Additional contacts (outside the top 5):**
- DefenseStorm: William Wetherill, CISO (linkedin.com/in/williamwetherill), CONFIRMED 2026-12-09.
- interface.ai: no identifiable security owner today. The CTO named in public sources is no longer in the role (live check), and the CTO and security lead are both being hired. No contact guessed; re-check when the hires are announced.
- Eltropy: no named security owner; Director of Information & Data Security being hired. Re-check monthly; the new hire's first 90 days is the best moment to reach out.

**Live LinkedIn check (2026-12-09):** 8 contacts checked, 6 CONFIRMED with current employer and title (York, Carter, Claypool, Gerard, McEachern, Wetherill) and 2 stale: Baker Hill's CISO had left the company, and interface.ai's CTO is no longer in the role. Both were removed. Live check caught 2 of 8 contacts stale (25%) — exactly why step 6 of the workflow is a live check before any send. Status and date are recorded per row in `target_contacts.csv`. Work emails were not collected (optional in the brief).

---

## 04. Workflow & Working Prototype

### End-to-end workflow (discovery → campaign-ready record)

| # | Stage | How | Output / QA gate |
|---|---|---|---|
| 1 | **Discovery** | FI-vendor lists: CU/bank core-integration marketplaces, CU league partner directories, fintech conference exhibitor lists, plus data-provider filters (industry + "credit union" keywords) | `company, domain` |
| 2 | **SOC 2 Type II fit** ← *prototype* | `verify_soc2.py` probes trust-center subdomains and security paths, then extracts an excerpt | status + URL + excerpt + timestamp. **Gate:** VERIFIED goes to step 3; UNCLEAR/NOT_FOUND goes to a 1-minute manual check (press release search) |
| 3 | **Size & geography** | LinkedIn company page (or provider) → employee count + HQ | Rule = employee count 50–500, US HQ |
| 4 | **Segment fit** | Does the company sell primarily to banks/CUs? (homepage + customer logos) | Excludes BaaS-to-fintech and agencies |
| 5 | **Prioritisation fact** | Search the newsroom/press wires for the last 12 months: AI launch, security hire, FI-count claim, new logos | One fact + URL + date; scored P1/P2/P3 |
| 6 | **Contact** | Persona search (CISO → Head of Security → VP InfoSec → VP Compliance), then **live LinkedIn check** | Name, title, URL, check date |
| 7 | **Email + verification** | Provider lookup + SMTP verification | Valid / catch-all / invalid; catch-alls held back |
| 8 | **Campaign-ready record** | Merge, plus a personalization line written from the fact (human-approved) | Row in the sequencer |

### Prototype: stage 2 (SOC 2 Type II verification)

- **Run:** `python3 verify_soc2.py candidates.csv soc2_verified.csv`. Python 3 stdlib only, no API keys, re-runnable.
- **Input:** CSV `company,domain`.
- **Output:** CSV `company, domain, status, evidence_url, excerpt, checked_at_utc, pages_tried`.
- **Statuses:** `VERIFIED_TYPE_II` / `SOC2_TYPE_UNCLEAR` (manual) / `NOT_FOUND` (manual or exclude).
- **Quality checks:** evidence must sit on a company-owned domain; an excerpt is stored for human review; each row is timestamped.
- **Manual steps:** press-release search for every UNCLEAR/NOT_FOUND row (caught Unit21, Eltropy, DefenseStorm, RiskExec); read each VERIFIED excerpt; check size/HQ and segment fit; find one prioritisation fact per account; live LinkedIn check of each contact before any send.
- **v1.1 change (made today):** the regex missed "SOC 2 Type I and Type II" (Unit21), so I added that pattern (the version in this repo is v1.1).

**Known limitations**
- It reads only static HTML. JavaScript-rendered trust centers and pages that block bots (RiskExec returned 403) come back as NOT_FOUND.
- It doesn't check press releases. Eltropy, DefenseStorm and RiskExec needed a manual check.
- The match is literal, so it can't judge claims. "SOC 2 Type 1 *to* SOC 2 Type 2" still matches, which is why a human reviews the excerpt.
- It doesn't check the date of the report, only that the statement exists.
- It runs one request at a time (polite, but slow).

### Measured (this run, 2026-12-09)

| Run | Companies | Wall time | Per company | VERIFIED by script | API cost |
|---|---|---|---|---|---|
| Original candidates | 15 | 123 s | 8.2 s | 10 | $0 |
| Additions batch 1 | 10 | 152 s | 15.2 s | 3 | $0 |
| Additions batch 2 | 14 | 112 s | 8.0 s | 8 | $0 |
| **Total** | **39** | **387 s** | **9.9 s** | **21 (54%)** | **$0** |

The funnel this run measured: 39 candidates went in; 17 qualified after size, geography and segment checks plus manual evidence. That is a **44% yield**.

### Estimated cost to scale to 1,000 qualified accounts (ASSUMPTIONS, not measured)

| Item | Assumption | Estimate |
|---|---|---|
| Candidates needed | 1,000 / 44% yield | \~2,300 domains |
| Stage 2 compute | 2,300 × 10 s ≈ 6.4 h single-threaded; \~1 h with 8 workers | \~$0 (laptop/VPS) |
| Manual SOC 2 review (UNCLEAR/NOT_FOUND ≈ 46%) | \~1,050 × 1 min | \~18 h |
| Size/HQ enrichment via data provider | $0.02–0.10 per record (vendor pricing to confirm) | $46–230 |
| Prioritisation fact (LLM-assisted search + human QA) | \~$0.03 LLM + 2 min human per account | \~$30 + \~33 h |
| Contact + email + verification | $0.10–0.30 per contact (to confirm) | $100–300 |
| **Total** | Labour at an assumed $25/h | **\~$180–560 in tools + \~51 h of labour (\~$1,300)** |

The dominant cost is human QA, not tooling. The next things to automate are the press-release search in stage 2 and the employee count in stage 3.

---

## 05. Outbound Messaging

**Connection logic.** The recipient owns the security answers (CISO / VP InfoSec). The verified fact shows their review load is real (FI customer count, a new AI product, new bank logos). The pilot lets them test the product on exactly that load, using one questionnaire they have already answered, with no commitment.

### Email 1 (template)

**Subject:** bank vendor reviews at {{Company}}

Hi {{FirstName}},

{{Personalization line}}

When a bank or credit union runs vendor due diligence, the security questionnaire usually lands with whoever owns SOC 2, and each one asks the same things in a different format.

We build drafts of those answers from your own approved material: SOC 2 report, policies, past questionnaires. Each answer cites its source, questions that need an SME get flagged, and your team approves everything.

Want to try it on one questionnaire you've already completed? We draft it from scratch and you compare it against what you actually sent.

Open to a 20-minute call to set that up?

{{Sender}}

### Personalised for SavvyMoney (Michael York)

**Subject:** bank vendor reviews at SavvyMoney

Hi Michael,

SavvyMoney now supports more than 1,600 financial institutions, and your trust center covers SOC 2 Type 2, CSA STAR and GLBA. I'd guess bank vendor reviews are a steady part of your team's week.

*(rest as template)*

Every claim is sourced: 1,600+ FIs comes from SavvyMoney's Oct 27, 2026 release; the certifications from trust.savvymoney.com, checked 2026-12-09. "I'd guess" signals inference, not a stated fact.

### Follow-up (day 4)

**Subject:** Re: bank vendor reviews at {{Company}}

Hi {{FirstName}},

The pilot is small on purpose: one questionnaire you already answered, plus the documents you would normally use to answer it.

You get back a draft with a source next to each answer, so the comparison is quick: which answers match what you approved and which still need a person.

If someone else on your team handles these, could you point me to them?

{{Sender}}

**Guardrails followed:** no time-saved numbers, no customer names, no guarantees. Only the capabilities listed in the brief.

---

## 06. Campaign Launch & Multi-Client Delivery

**First hypothesis.** SaaS vendors to community banks and CUs reply and book pilot meetings at a higher rate than generic US SaaS, because FI due diligence makes questionnaires frequent and repetitive. Test it against a control cell of 100 generic US SaaS accounts with SOC 2 Type II, same offer, same copy.

**Ready before launch:**
- Client sign-off on the claims list and the pilot terms: NDA, which documents are needed, turnaround time.
- A "qualified meeting" definition agreed in writing.
- Warmed sending domains (separate from the client's main domain), SPF/DKIM/DMARC set up, and an inbox-placement test.
- All contacts live-checked.
- Suppression list: client customers, open opportunities, competitors.
- Reply-handling playbook and a CRM handoff field map.

**Qualified meeting:**
- Held, not just booked, with the security/compliance owner (or someone they delegate) at an ICP account.
- They confirm they answer security questionnaires on a recurring basis (the client sets the minimum volume).
- They agree to discuss running the pilot on a past questionnaire.

**Outcomes tracked:** delivered, bounce rate, positive reply rate, meetings booked, meetings held, qualified meetings, pilots started. Each is tracked per segment cell, per personalization signal and per persona.

**Replies and handoff:**
- Replies are classified within 4 business hours: positive, referral, objection, not now, unsubscribe.
- Positive replies get calendar links on the client's calendar.
- Referrals are re-sequenced to the referred person.
- Each handoff is a CRM record plus a short brief: account facts, signal used, reply text, persona.
- The client confirms acceptance within 24 hours, and disputed meetings are reviewed weekly.

**Continue vs change (after \~300 contacts per cell):**
- *Continue* if the FI-vendor cell beats control on positive replies and has at least 1 qualified meeting per \~100 contacts (assumption; set with the client).
- *Change messaging* if opens and deliverability are fine but replies are low.
- *Change offer* if replies are positive but meetings don't happen ("send me info").
- *Change segment* if objections cluster around "we use a trust center, we don't get questionnaires."

**Five clients at once**
- *Reused across clients:* the stage 1–8 pipeline and scripts, QA checklists, sending infrastructure templates, reply taxonomy and handoff format, reporting dashboard.
- *Tailored per client:* ICP and signals, verification rules (SOC 2 is specific to this client), claims list, copy, and the qualified-meeting definition.
- *Roles:*
  - Campaign strategist: 1 per \~5 clients. Owns segment, offer and copy.
  - Data/research ops: shared. Runs the pipeline and QA.
  - Deliverability owner: shared.
  - SDR/reply handler: about 1 per 2–3 clients.
  - Account lead: client communication.
- *Cost tracking:* time logged per client per pipeline stage, tool spend tagged by client (enrichment credits, mailboxes, LLM calls). The metric reported is cost per qualified meeting, per client.

---

## 06b. Service Economics & Assumptions

Assumptions to define (the $12K ACV belongs to the client's product, not the outbound service):
- Retainer and/or per-meeting fee
- Contacts per client per month
- Mailboxes and domains per client, and their monthly cost
- Enrichment cost per record (measured above for stage 2: $0)
- Labour hours per stage, per 100 accounts (the estimate above is \~5 h)
- Loaded hourly rates by role
- Reply, meeting and qualification rates
- Client churn and ramp time
- Strategist and SDR capacity (clients per person)

---

## Trade-offs, what remains and next steps

**Trade-offs made within the 4 h**
- Implemented one stage well (SOC 2 fit verification, the biggest data-quality risk) instead of a shallow end-to-end pipeline.
- Company size comes from public LinkedIn snapshots; the live check was reserved for contacts, where staleness hurts most.
- Work emails not collected (optional in the brief).
- Skipped Notion for a public repo: faster, and it shows the code.

**Completed:** segment & ICP, 17 accounts with sourced evidence, top-5 contacts live-checked, re-runnable verifier with measured cost, emails + personalisation, 1-page memo.

**Remains (UNFINISHED):** prioritisation facts for Glia, Quavo and Akoya; live re-check of company headcounts; Eltropy and interface.ai security owners once hired.

**Next steps (in order)**
1. Add press-release search to stage 2 (it would have caught Eltropy, DefenseStorm and RiskExec automatically).
2. Automate the headcount check.
3. Find and verify work emails for the top 5.
4. Harden the verifier (v1.2; v1.1 is kept unchanged because the measured results above come from it):
   - distinguish BLOCKED (401/403/429) from NOT_FOUND;
   - store the final URL after redirects as the evidence URL;
   - also probe the bare domain, not only `www.`;
   - flag "in progress" / "working towards" language as UNCLEAR.
5. Launch the test cell vs control as described in the memo.

## Submission checklist

- [x] Segment selected and justified → §01
- [x] Exclusion and prioritization criteria defined → §01 (exclusions, signals, size rule) · §02 (P1–P3 rules)
- [x] Sample of 15–20 companies prepared → §02, target_accounts.csv (17)
- [x] Sources supporting company facts provided → target_accounts.csv (LinkedIn, SOC 2 URL + excerpt + date, prioritisation fact source)
- [x] Contacts identified for five priority companies → §03, target_contacts.csv (live-checked 2026-12-09)
- [x] End-to-end workflow outlined → §04
- [x] Reproducible working prototype implemented → verify_soc2.py
- [x] Run instructions included → §04 "Prototype"
- [x] Cost estimate for scaling to 1,000 companies prepared → §04 (measured vs estimated)
- [x] Initial email, follow-up, and personalization example prepared → §05
- [x] Campaign launch and multi-client delivery memo prepared → §06 (economics in §06b)
- [x] All links and supporting materials are accessible for review → public GitHub repo, no login
- [x] Tested in an Incognito / Private window
- [x] Link ready to submit

- **Actual time spent:** \~3 h on 2026-12-09 (16:15–19:20 -03), AI-assisted with Claude Code; segment, rules and priorities decided and reviewed by me.
