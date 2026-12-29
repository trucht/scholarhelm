# ScholarHelm Radar

[Open the latest checks](https://github.com/trucht/scholarhelm/actions/workflows/radar.yml). Select a run to see the summary. Download the radar artifact for the details.

The scheduled job checks the [source index](../skills/scholarhelm/references/sources.json) and [additional pages](sources.json) at 00:17, 06:17, 12:17 and 18:17 UTC. Runs may be late. Check the latest successful run before relying on the monitor.

- **Baseline** means a first observation, a replaced source URL or an expired cache. Old links do not trigger new alerts.
- **Changed** means page text, tracked links or PDF bytes differ. Layout changes can cause noise. An unchanged link can point to a revised document. Add important PDFs directly.
- **Unavailable** means a failed check. The last successful snapshot is retained when available. Check the source manually and respect access limits.
- **Unchanged** only applies to the content the monitor could read. It does not run JavaScript or inspect private feeds.

The artifact includes report.json with check times and new links, candidates.json with unverified links on approved hosts, and state.json with fingerprints and links. No applicant profiles are needed. Review the issuing authority, intake, award duration, costs and eligibility before recommending a lead. Add approved public URLs through a reviewed change to sources.json. Never submit private or signed URLs.

Run locally with `python3 -B tools/radar.py` from the repository root. Keep output/radar/state.json between runs. The job does not contact applicants, create pull requests or change the skill.

[Set up AI review, draft source proposals and private alerts](review.md).
