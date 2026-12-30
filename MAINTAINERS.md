# Preparing a public preview

This is a release checklist for the owner. It does not publish anything automatically.

## Before creating a public repository

- Confirm the project name, copyright attribution and [MIT license](LICENSE). Keep [third-party notices](THIRD_PARTY_NOTICES.md) and the embedded diagram notice.
- Extract the source archive into a clean directory. The repository root should contain `README.md`, `plugin.json`, `.github/`, `skills/`, `tests/` and `docs/`. Check hidden files. Keep applicant materials, local exports and private histories outside it.
- Review the staged file list and contents, including embedded ZIPs and slide templates. Do not publish a parent workspace or a development history containing private files.
- Start with a private draft if review is pending. With GitHub Desktop, create a clean repository, copy the project contents into its root, review the changes and commit. Publish only to the intended account and visibility. [GitHub Desktop guide](https://docs.github.com/en/desktop/adding-and-cloning-repositories/adding-an-existing-project-to-github-using-github-desktop).

## Configure GitHub

1. Enable Issues. Put [the forms](.github/ISSUE_TEMPLATE/) and [the pull request template](.github/pull_request_template.md) on the default branch. Verify that **New issue** shows the four choices and that a new pull request contains the checklist.
2. Enable [private vulnerability reporting](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository) when available. Confirm the private route before inviting sensitive reports.
3. Enable Actions and check [Offline quality checks](.github/workflows/check.yml). Where supported, require the `quality` check before merging. Keep workflows read-only and avoid secrets on untrusted contributions.
4. Optional labels include `needs-evidence`, `verified`, `deadline-sensitive`, `needs-test` and `released`. The forms work without pre-created labels. Triage deadlines first and record decisions in the issue.
5. Link directly to the checked ZIPs under `packages/`. Never publish local regression fixtures.

## Review and package

Follow the [contributor checks](CONTRIBUTING.md#run-checks-locally). Make sure the manifest and visible preview version agree. Review every change in eligibility logic, consent, file access or release packaging. A failing critical case blocks release.

Run the following command from the project root after checks pass. Choose a fresh destination each time.

```sh
python3 -B tools/build.py --artifacts output/preview
```

The command writes `ScholarHelm.txt`, `ScholarHelm-skill.zip`, `ScholarHelm-plugin.zip`, `minh.html` and `SHA256SUMS.txt`. Keep the release directory outside the tracked source. Check that the skill ZIP contains one scholarhelm folder. The plugin ZIP must include a root manifest and a skills folder. Check both for notices and unintended data.

### Manual release checks

- Try the text guide in a plain chat. Import the skill ZIP in Claude and the plugin ZIP in ChatGPT where permitted. Run the [fictional example](INSTALL.md#check-the-installation). Verify discovery in Codex on a clean account. If any route is untested, say so in the release notes.
- Test the chat guide and open the finished example slides. Confirm there are no input fields.
- Verify both language catalogues. Check new official links and record the check date. A synthetic test cannot verify a live deadline.
- Create a preview release only after owner approval. Attach the generated files with a short change summary, known limitations and update instructions. A GitHub release is independent of OpenAI directory review.
- If a serious issue escapes, pause distribution, identify affected versions and direct users to a known good build. Keep a regression test for the next release.

## Turn a repeated request into a check

- Group voluntary reports by the behaviour that failed and the version used. The report alone cannot identify the installed skill or model. Give priority to privacy, false eligibility and missed deadlines even if reported once. For the rest, prioritise repeated, unresolved problems. Keep scholarship updates on the evidence route below.
- Check whether the cause was a missing source, a tool limit, misunderstood constraints, weak guidance or presentation. Distinguish a new goal from a repeated request. Only change a shared rule for a reproducible pattern. Keep individual preferences local.
- Reproduce the miss using the [paired checks](CONTRIBUTING.md#check-a-fix). Pick the smallest change that should prevent the first miss. Verify the next reply and an unaffected control. Try a fresh paraphrase. Record the versions, model, tools, date, expected result and observed marks in the pull request. Require review and passing checks. Stop or roll back if the control regresses.
- Link the fix and version to the issue. After an update, compare first-reply usefulness, next-reply resolution and repeat counts in comparable groups. Count only explicit yes ratings as successes, report partial separately and exclude missing ratings and nonexistent follow-ups. Report sample sizes. Complaint counts cannot estimate satisfaction across all users.

The [demo check](.github/workflows/worksheet.yml) captures the scripted conversation and verifies the exported slides.

## Review a scholarship tip

Match the issuer, award, programme code, applicant route and cycle. Prefer a dated correction from the authority responsible for that stage. Preserve independent nomination deadlines. If sources conflict, note the unresolved point and earliest plausible deadline. Post the verified result with a public link and check date. Add a durable discovery link or regression case where useful, then close with the resolution.

[Issue form configuration](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository) · [Pull request templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository)

## Publish a stable version

1. Update the version in plugin.json, SKILL.md and ScholarHelm.txt. Add a dated or versioned entry at the top of CHANGELOG.md and review the public package allowlist.
2. Run `python3 -B tools/build.py`. Commit version.json, both ZIPs and the generated plugins/scholarhelm folder with the sources. Never edit generated copies directly.
3. Review the changes and require the quality check before merge. Marketplace clients follow main independently of the release job. A failed release does not stop them from fetching main.
4. A version.json push on main runs the release workflow. It verifies checksums and publishes the tested commit as vX.Y.Z. If publication is interrupted, inspect the tag and draft before retrying. Never overwrite published assets. For rollback, publish the previous code under a higher patch version and document the reason.
