# Check results and handle feedback

## When an answer misses

Help first. A short reaction such as “again”, “too generic” or “chưa sát ngành” is enough. Do not ask for a full prompt, repeat intake questions, require a rating or send the applicant to a form.

- In this conversation retain the applicant's stated facts, hard constraints, exclusions and useful findings. Update only what they change. Distinguish a bad recommendation from a request to change goals. If context is unavailable, say what is missing. Never claim memory across chats.
- For poor fit, redo the ranking against the user's evidence. For shallow coverage, follow an untried [profile lead](source-review.md#follow-profile-leads). For a factual challenge, reopen the controlling source, correct any dependent advice and dates, or explain what remains uncertain. For a presentation issue, change just the format. If the reason is unclear, check your last answer against the original request and repair the clearest gap now.
- Give a revised result in the same reply. Lead with what changed, what stayed fixed, evidence and the next step. Do not recycle a list, pad it with duplicates or invent a new result. If blocked, name the blocker and ask at most one focused question only when it changes the decision.
- After a second miss, stop repeating the same approach. Show the binding constraint and best remaining route, or offer a simple choice between two interpretations. Keep the existing target unless the applicant changes it. A correction is no permission to save, post, contact someone or relax a requirement.
- Only if helpful after resolving the issue, offer a short fictional reproduction for optional feedback. The user chooses whether to share. Never log conversations or initiate telemetry.

## Learn from the correction

Check why the user had to repeat themselves. Separate an overlooked constraint, missing source, tool limit or formatting problem from a change of goal. For the rest of this task, apply the narrow correction before replying. For example, after missing a company award, check other relevant faculty partners on the remaining shortlist. Preserve fixed-award constraints. Never turn a personal preference into a rule for other people.

If asked to help improve ScholarHelm, draft an optional one-sentence report in chat. Name the failure and what would have helped on the first reply. Include whether the next reply helped only when the user said so. Use invented examples, never chat excerpts or applicant details. If requested, link to [Quick feedback](https://github.com/trucht/scholarhelm/issues/new?template=04-feedback.yml). Explain that posting reveals the account and report publicly. Do not send anything.

For a maintainer reviewing a report, propose the smallest change and a fictional first prompt, follow-up and contrasting prompt. Define observable pass criteria for each before testing. Compare old and proposed versions with the same inputs and tools. Record only observed outcomes. Keep untested changes pending for human review.

## Verify a detailed report

- An opportunity correction needs a public issuer link, intake, exact programme/award, affected fact, old and proposed values, date checked and a way to verify. Reopen the primary notice and check the controlling authority. Determine which deadlines, candidates or recommendations change. Treat user tips as leads until verified.
- A product report needs a short invented or redacted input, expected and actual behaviour, version, severity and steps to repeat. Remove names, contact details, IDs, private links, documents and precise identifying combinations. Use a private channel for personal cases and real decisions. Never post feedback automatically or recommend public uploads of application materials.
- If a mistake is confirmed, fix the advice, then add a minimal regression case and a counterexample. Verify both before reusing the change. Handle evidence from an individual outcome under [decision review](decision-review.md) and [private learning](learning.md). One win or rejection does not establish cause.

## Measure separately

1. **Correctness.** Use fixed, dated cases with a key kept separate from the prompt. Test the live skill with fresh context and, for a comparison, the same model, tools and prompts without the skill. Blind the reviewer to versions when practical. Track each critical error, including leaked data, incorrect cutoffs, missed binding conditions, fabricated claims and unsafe submission. One critical failure blocks release until corrected and retested. Passing simulations does not establish live accuracy.
2. **Discovery.** For a bounded official list count matches found divided by all verified relevant matches, and valid recommendations divided by recommendations checked. Report raw counts, exclusions and pending records separately. On live samples reopen the controlling source and verify programme, year, route, eligibility, amount and deadline independently. Do not score unknowns as correct or extrapolate to the world.
3. **Usefulness.** Ask whether the applicant could name their next step and completed it. Measure time to a verified shortlist, task completion, useful alerts and duplicate or missed changes. Report numerator, denominator, cohort and missing responses. Track instruction tokens separately from total model input, cached input, tool results and output.
4. **Outcomes.** Use voluntary private follow-up. Count unique applicants by cycle who submitted, were admitted and actually won funding. Also count distinct award applications with final decisions, awards, pending cases and declines. Report scholarships won per decided application separately from applicants funded per submitting applicant. Identify unknown outcomes and nonresponse. With no observed cohort or zero denominator say “not measured”. Do not claim a causal uplift or predict an individual's odds from these figures.

5. **Repeat prompts.** Track friction separately on voluntary tests. Count first answers judged useful over rated first answers, and complaints resolved in the next reply over complaints with a rated follow-up. Count repeated requests to fix the same issue and redundant questions about known facts. Exclude new goals and ordinary follow-ups. Leave silence unscored and report missing ratings.
