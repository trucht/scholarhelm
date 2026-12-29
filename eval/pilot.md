# What the tests establish

## Early conversation pilot

A reviewer compared two runs of one model on the first eight [fictional prompts in Vietnamese](cases.json). One run used the early skill and one used the base assistant. Each run received all eight questions together, without browsing. The reviewer knew which was which.

Both runs met all eight core criteria. The prompts covered nomination deadlines, costs over the full course, programme codes and intake, hypothetical rejections, application status, missing denominators, another person's privacy and essay rules. On the status question the guided assistant suggested checking the portal or receipt email. On the funding question both runs missed a written renewal confirmation. The guidance was revised afterwards.

This small pilot predates changes to consent, preparation and search scope. It does not establish an advantage over the base assistant, live accuracy or a scholarship success rate.

## Follow-up checks

The last three prompts were added later and have no pilot scores. In a separate multi-turn run, ask for a shortlist, then say only “too generic” and verify a new in-scope source was checked. Repeat with “shorter” and expect a shorter answer with the same constraints and critical dates. Check that feedback stays in chat. Count redundant questions and retries on the same issue. Score first answers and the first reply after feedback separately, leaving unrated replies out of both denominators. Use fictional profiles or voluntary anonymous counts only.

## Additional manual cases

The earlier team recorded the following observations separately from the eight prompts.

| Scenario | Behaviour observed |
| --- | --- |
| One fixed award, flexible institution | Kept the award and checked eligible programmes |
| Vocational study, open to any funding | Asked about intake, eligibility and affordable cost |
| “Asian scholarships” without context | Distinguished study destination from applicant eligibility |
| Asked what file sorting and CV review do | Explained them and asked before accessing files |
| Nomination on 9 February, funding deadline on 15 February, second-year housing unknown | Prioritised nomination and flagged the unresolved cost |

## Release checks

Run the [offline suite](../CONTRIBUTING.md#run-checks-locally) from a clean checkout. The initial preview had 28 Python tests. The current package adds checks for document links, community sources, languages, colour contrast and an isolated plugin extraction. The simulated browser test is separate.

The fault probe deliberately introduces eight changes into disposable copies. Each test runs against the original first. The faults concern deadline order, exclusion, missing evidence, programme scope, consent, unsafe slide text, missing placeholders and activating unverified lessons. Detecting these examples says nothing about faults outside this set.

For a future comparison, use the same model, tools and tasks, randomise the order, hide version labels from reviewers and score the next action separately from factual accuracy. Test withdrawn permission and instructions embedded in documents. For live searches start from a bounded official list, count verified matches, omissions and pending checks, and review the sources independently.

Measure outcomes only from voluntary follow-up. Report the number of eligible participants, respondents and unknown outcomes. Keep applicants separate from applications and pending decisions separate from final results.
