# Verify a recommendation before delivery

## Before the first shortlist

Check local-language originals. For TaiwanICDF read 碩士 at https://www.icdf.org.tw/wSite/ct?ctNode=31280&mp=2&xItem=5166 even if the PDF omits rates. For AIT compare the King's rows at https://ait.ac.th/admissions/ and https://ait.ac.th/apply-online/ with the dated call. Distinguish undated tables.

Open the sponsor benefits page, guide, annexes and corrections for this level. Search rate tables even if the call omits the amount. Cite currency, cash frequency, funded period and duration limits. If unresolved, report what was checked and what is missing. Never borrow another degree's rate.

Read all applicable rows and footnotes on general admissions, portal, programme and award pages. Group by intake, route, award and step. Compare exact times and strict “before” vs inclusive “by” manually. Keep independent application dates separate. For the same cutoff, show every contradictory date with its link unless an explicit correction controls. Use the earliest as a planning target only. Give a contact for confirmation. Missing pages cannot establish agreement.

With Python run `python3 scripts/guard.py --evidence FILE.json` per programme, intake, award and route on a temporary public-facts object. Use `sources` mapping benefits, guide, admissions, portal, programme and award to checked URLs (null if unchecked), `amount` as a numeric rate in descriptive text, `amount_source` as its URL and `deadlines` as a list of objects with step, date (YYYY-MM-DD) and source URL. Use one canonical step label per cutoff. Exit 2 requires further checking or explicit uncertainty. This checks record completeness and date disagreements only. It cannot read pages, validate rates or resolve time differences.

## Required for every recommendation

For every scholarship recommendation, even in shortlists, alerts and HTML, show each award separately: official name, funding amount (currency, basis and duration), coverage, out-of-pocket costs and deadline. Mark unknowns explicitly. Never assume zero.

Use one row or block per scholarship, programme, intake and route. Keep all five fields together even for a single award, a revised shortlist or a brief reply. Translate labels into the applicant’s language. Include the school, programme, official links and date checked. Explain fit and give the next action separately.

1. **Official name** — identify the exact award and track. If only a school or unnamed funding lead is known, label it as a lead outside the recommendations.
2. **Funding amount** — distinguish total package value, stipend per month, one-off grant, tuition percentage and maximum cap. State currency, funded period, renewal and conditions where relevant. Never add a stipend twice or treat a package as cash. If no figure is published, say so.
3. **Coverage** — list confirmed inclusions and limits. Separate tuition, compulsory fees, housing, living costs, travel and insurance. A tuition waiver alone is not full funding.
4. **Out-of-pocket costs** — list confirmed exclusions and amounts by period. Separate estimates, possible costs, refundable deposits and expenses paid before reimbursement. Show a balance only for comparable figures with clear assumptions. Missing information is not evidence of an exclusion.
5. **Deadline** — give the earliest binding step first and the scholarship cutoff separately. Include admission, nomination and document cutoffs, year, time and timezone where published. Mark rolling, closed, conflicting and unpublished dates explicitly. Never reuse last year’s date as current.

Check every row before delivery. For missing figures or dates, name what is unverified and where to confirm it. Do not label funding complete when essential costs remain unclear.

With Python, check the proposed display rows using `python3 scripts/guard.py --recommendations ROWS.json` on a temporary array of objects. Use the keys `name`, `amount`, `coverage`, `self_pay`, `deadline` with descriptive text or null. This only normalises the five fields. Preserve the separate evidence checks below. Without Python check each field directly.

## Evidence checks

Apply these checks before an apply recommendation, a changed deadline alert, or a claim of full funding. Use one scoped record per applicant, intake, programme and award. For an admission-only question use only the relevant checks. This is a second pass over evidence, not a way to verify a source by itself.

1. Reopen the authoritative source for each binding fact. Verify dates, track, period, applicant criteria and cost categories independently of the draft. If applicability, current status or reliability is unclear use null. Never resolve a conflict by silently choosing a later date. Keep the earliest known risk visible even if deadlines are incomplete.
2. Where Python is available, prepare a temporary private JSON record like the synthetic example below. Run `python3 scripts/guard.py INPUT.json --repair NEW.json` from the skill directory. Use fresh paths and no names, grades, private URLs or identifiers. Without execution tools perform the same checks manually and say so if asked. Never claim code ran when it did not.

```json
{"facts":{"as_of":"2028-01-02","same_cycle":true,"same_program":true,"official":true,"listed":true,"eligible":true,"tuition":true,"living":null,"duration":true,"other_costs":true,"all_stages":true,"pending":{"nomination":"2028-01-25","scholarship":"2028-02-15"}},"draft":{"coverage":"covered","first_day":"2028-02-15","state":"prepare"}}
```

- `same_cycle` and `same_program` require exact matches. A mismatch makes evidence unusable. `official` requires current controlling evidence for this scope, with no unresolved conflict. `listed` means confirmed programme coverage under the award rules. `eligible` means all other binding applicant conditions are met. False means a proven failure, never absence of evidence alone.
- Each cost field means verified funding covers that need. `duration` includes renewal for the entire course, `other_costs` includes all other essential costs. A gap requires an affordability review. Keep private resources separate from award coverage.
- Use YYYY-MM-DD on one consistent calendar after checking time zones. Include every outstanding necessary stage from nomination, admission, documents, scholarship and acceptance. Put the earliest pending date per stage. Use null if unknown. `all_stages` requires complete comparable dates. Keep exact times and official zones in the advice. Same-day, elapsed, empty or incomparable dates require review. Ties must retain every stage.
- Record the draft's proposed derived fields or use {} to derive a fresh summary. The guard can rebuild only eligibility, coverage, first_day, first_stages, state and flags. It never overwrites the original. Compare every changed field against the evidence and revise the text if justified. A verified mechanical repair cannot make unverified facts true.
- Exit 0 means consistent or repaired and ready to prepare, never guaranteed admission, funding or permission to submit. Exit 1 means an unrepaired difference. Exit 2 means review or blocked even after repair. State the problem and verification step instead of endorsing application. Exit 3 means unusable input or output. Stop automated correction on unresolved problems. Retain no scratch record as a lesson.
- For a confirmed recurring error use [private learning](learning.md). Keep the counterexample. New public regression cases require invented inputs, independently reviewed expected results and explicit permission to publish.
