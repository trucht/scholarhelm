# Preparing a public preview

This is a release checklist for the owner. It does not publish anything automatically.

## Before creating a public repository

- Confirm the project name, copyright attribution and [MIT license](LICENSE). Keep [third-party notices](THIRD_PARTY_NOTICES.md) and the embedded diagram notice.
- Extract the source archive into a clean directory. The repository root should contain `README.md`, `plugin.json`, `.github/`, `skills/`, `tests/` and `docs/`. Check hidden files. Keep applicant materials, local exports and private histories outside it.
- Review the staged file list and contents, including embedded ZIPs and slide templates. Do not publish a parent workspace or a development history containing private files.
- Start with a private draft if review is pending. With GitHub Desktop, create a clean repository, copy the project contents into its root, review the changes and commit. Publish only to the intended account and visibility. [GitHub Desktop guide](https://docs.github.com/en/desktop/adding-and-cloning-repositories/adding-an-existing-project-to-github-using-github-desktop).

## Configure GitHub

1. Enable Issues. Put [the forms](.github/ISSUE_TEMPLATE/) and [the pull request template](.github/pull_request_template.md) on the default branch. Verify that **New issue** shows the three choices and that a new pull request contains the checklist.
2. Enable [private vulnerability reporting](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository) when available. Confirm the private route before inviting sensitive reports.
3. Enable Actions and check [Offline quality checks](.github/workflows/check.yml). Where supported, require the `quality` check before merging. Keep workflows read-only and avoid secrets on untrusted contributions.
4. Optional labels include `needs-evidence`, `verified`, `deadline-sensitive`, `needs-test` and `released`. The forms work without pre-created labels. Triage deadlines first and record decisions in the issue.
5. To host the optional worksheet, choose **Settings → Pages → Deploy from a branch**, select the default branch and `/docs`. Verify that this directory contains only public assets. [GitHub Pages setup](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

## Review and package

Follow the [contributor checks](CONTRIBUTING.md#run-checks-locally). Make sure the manifest and visible preview version agree. Review every change in eligibility logic, consent, file access or release packaging. A failing critical case blocks release.

Run the following command from the project root after checks pass. Choose a fresh destination each time.

```sh
python3 -B tools/build.py --artifacts output/preview
```

The command writes `ScholarHelm.txt`, `ScholarHelm-skill.zip`, `ScholarHelm-plugin.zip`, `ScholarHelm.html` and `SHA256SUMS.txt`. Keep the release directory outside the tracked source. Check that the skill ZIP contains one scholarhelm folder. The plugin ZIP must include a root manifest and a skills folder. Check both for notices and unintended data.

### Manual release checks

- Try the text guide in a plain chat. Import the skill ZIP in Claude and the plugin ZIP in ChatGPT where permitted. Run the [fictional example](INSTALL.md#check-the-installation). Verify discovery in Codex on a clean account. If any route is untested, say so in the release notes.
- Have someone unfamiliar with code try the English quick start. Check the Vietnamese form, download the blank kit, open the example slides offline and print. Test narrow and wide views and a dark-themed preview.
- Verify both language catalogues. Check new official links and record the check date. A synthetic test cannot verify a live deadline.
- Create a preview release only after owner approval. Attach the generated files with a short change summary, known limitations and update instructions. A GitHub release is independent of OpenAI directory review.
- If a serious issue escapes, pause distribution, identify affected versions and direct users to a known good build. Keep a regression test for the next release.

## Review a scholarship tip

Match the issuer, award, programme code, applicant route and cycle. Prefer a dated correction from the authority responsible for that stage. Preserve independent nomination deadlines. If sources conflict, note the unresolved point and earliest plausible deadline. Post the verified result with a public link and check date. Add a durable discovery link or regression case where useful, then close with the resolution.

[Issue form configuration](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository) · [Pull request templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository)
