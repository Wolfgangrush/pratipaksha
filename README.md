# PRATIPAKSHA — the adversarial twin

**विधि लिखित · Vidhi Likhit** — an opposing-counsel simulator for Indian legal documents.

PRATIPAKSHA (प्रतिपक्ष, "the opposing side") red-teams *your own draft* before the real opponent does. Point it at a petition, plaint, written statement, appeal, application, contract, notice, or opinion, and it returns a severity-ranked **attack report**: which ground / prayer / clause gets attacked, **how**, the **grounded counter-authority** the other side will cite, and the **defensive fix** — so you walk in already hardened.

It is **decision-support, not legal advice**, and not a black-box odds model. Every attack is explainable, and every counter-authority is either web-verified this run (with its source) or flagged `[VERIFY]` as doctrine-only.

## Two guarantees

1. **Anti-hallucination.** A named citation appears in the report **only** if a live web lookup this run confirmed both that it exists and that it stands for the stated proposition — with the source listed. Parametric memory is never enough; unconfirmed authority is flagged `[VERIFY]`, never asserted. If web access is unavailable, every named cite is downgraded to `[VERIFY]`.
2. **Read-only.** It never edits, overwrites, moves, or deletes your source document or any existing file. The only thing it ever writes is a brand-new, timestamped `*-pratipaksha-report-*.md` in a neutral reports directory.

## What it covers

Document-type-aware attack batteries:
- **Offensive civil/writ pleadings** — limitation & laches, locus, maintainability & jurisdiction, cause-of-action element gaps, suppression of material facts, prayer overreach, interim-relief triad, verification/affidavit defects.
- **Defensive pleadings** — non-traverse admissions (O.VIII rr.3–5 CPC), missed limitation shield, preliminary objections, set-off/counter-claim.
- **Contracts** — counterparty redline anticipation, ambiguity exploits, missing protections, Indian enforceability traps (s.27 / s.74 ICA, stamping), hold-the-line vs tradeable.
- **Notices/demands** — statutory pre-conditions (s.106 TPA, s.138 NI Act, s.80 CPC), service proof, over/under-claim, limitation.
- **Opinions/strategy memos** — strongest counter-thesis, ignored adverse authority, load-bearing assumptions.
- **Criminal pleadings** — sanction to prosecute, cognizance & limitation, bail triple-test, quashing categories.
- **Arbitration** — s.8 reference, s.9/s.17 interim, s.11 appointment, s.16 waiver, s.29A mandate, and the commonest failure of all: a merits appeal dressed as a s.34 setting-aside petition.
- **Appellate** — appeal vs revision vs SLP vs review vs LPA: whether the order is appealable at all, whether a substantial question of law is actually formulated, delay, and scope discipline (review is not a rehearing).
- **Execution & objections** — s.47 CPC, executability and nullity, limitation (12 years under Art. 136 Limitation Act 1963 vs 3 years for mandatory injunctions under Art. 135), third-party objections under O.21 rr.58 and 97–101.
- **Consumer** — the commercial-purpose exclusion, pecuniary slabs keyed to the consideration paid (₹50 lakh / ₹2 crore under the 2021 Rules), two-year limitation, deficiency vs unfair trade practice.
- **Direct tax** — form and limitation per forum, reassessment procedure, the twin conditions for revision, penalty limb, stay deposit.
- **Rent control** — which State Act displaces the general law, ground ingredients (bona fide need's comparative hardship; sub-letting's three limbs), summary-track mechanics, standard-rent methodology.
- **Family** — jurisdiction, ground ingredients pleaded with particulars rather than adjectives, condonation, maintenance disclosure, the welfare test in custody.
- **Company & insolvency** — locus and threshold, debt and default on the record, the pre-existing-dispute defence, limitation and acknowledgment.

Every document also runs a **threshold-gate pass** first — the objections that kill a case at the door regardless of merits: pre-institution mediation under s.12A Commercial Courts Act, jurisdiction on all three axes, court fee on the relief actually claimed, res judicata and its Explanation IV, O.2 r.2 relinquishment, limitation, non-joinder of a necessary party, alternative efficacious remedy, and authority to sue.

Contracts additionally carry a **specific-performance** battery: the Specific Relief (Amendment) Act 2018 made enforcement under s.10 the rule rather than a discretionary favour and deleted the old general discretion, so the attack moved into the statutory bars — s.14, s.11(2), and above all the s.16 personal bars, where readiness and willingness must be pleaded as a continuous fact and borne out by conduct.

Plus a **statute-currency check** keyed to the date of cause/offence — IPC↔BNS, CrPC↔BNSS, IEA↔BSA — so the report never cites a repealed code.

## Use

Drop `agents/pratipaksha.md` into your Claude Code agents directory (`~/.claude/agents/pratipaksha/`), then:

> *"pratipaksha — red-team `<path-to-draft>`"*

Supply an optional companion record (case-facts, annexures, the order under challenge) to enable pleading-vs-record checks.

### Prerequisites

- **`.docx` extraction:** `pandoc`
- **`.pdf` extraction:** `pdftotext` and `pdftoppm` (from Poppler)
- **Scanned PDF OCR fallback:** `tesseract` (used via stdout pipeline with `pdftoppm`)

## Privacy & privilege notice

- **Cloud AI processing:** Any case document, draft, or companion record you load is sent to the cloud AI model you use (Claude or Gemini). The model sees the real names, numbers, and figures present in those documents.
- **No built-in pseudonymisation:** Any `[Placeholder]` labels in companion `case-facts` notes are a drafting aid, **not** a privacy control.
- **Redact before loading if confidentiality requires it:** Remove or mask client identifiers, party names, and privileged facts before loading documents. You can use the separate `pseudonymisation-gateway` repository by hand for this as an optional manual step.
- **External web queries:** When citation verification is active, `WebSearch` and `WebFetch` queries leave your machine to search engines and legal-reporter sites. The agent is instructed to strip party names and confidential facts before searching, and you can request **offline / no-search mode** to prevent all web lookups (all authorities will then be flagged `[VERIFY]`).

## Status

Build #4 of the Vidhi Likhit frontier family. Free and open source, MIT licensed.
