# Contributing to ScholarHelm

A correction to one deadline can save someone a missed application. You can help even if you have never written code.

[Report a scholarship](#scholarship-update) · [Report a bug](#bug-or-incorrect-advice) · [Suggest an improvement](#idea-or-translation) · [Send a pull request](#send-a-pull-request)

## Start with an issue

Search existing **Issues**, including closed ones. If you find the same award, cycle and issue, add the missing public evidence there. Otherwise select **Issues → New issue** and choose a form. Write in English or Vietnamese. Keep official programme names and codes in their original language.

**Everything in a public issue can be copied.** Leave out real applicant names, contact details, grades, application IDs, transcripts, CVs, letters, private URLs and chat exports. Use invented examples. For a possible disclosure of private information, stop and use [the private reporting route](SECURITY.md).

### Quick feedback

Use [Quick feedback](https://github.com/trucht/scholarhelm/issues/new?template=04-feedback.yml) if you had to ask again. One sentence is enough. For example, “I asked twice for company scholarships and the second reply still only showed government awards.” You can also choose **Góp ý** in the offline worksheet, pick a problem and preview the short note. The worksheet only includes the selections you make there and its own version. Your GitHub account and anything you choose to post will be public.

### Scholarship update

Use this form for a missing opportunity, revised terms, a closed route or a broken official link. One issue should cover one award, intake and route.

- Link to the issuer’s public call, correction or official programme list. Give the section or page number if possible. Use a public landing page without login tokens.
- Identify the programme, degree, location, cycle and application route. Describe the previous and proposed claims. For deadlines give the stage, date, time and time zone exactly as published. Say when something is missing.
- Explain who is affected and which decision changes. Separate nomination, admission, funding and acceptance dates. Distinguish tuition from living costs and renewal.

**Example of a useful correction, with fictional details**

> The guidance treats 15 February 2028 as the first deadline. The faculty nomination window for programme ABC closes on 25 January. Direct applicants follow a different route. Please show the earlier date for nominees only.

A real report also needs an official URL and a date checked. A blog or personal result may suggest what to investigate. It cannot establish a new rule.

### Bug or incorrect advice

Use this form when the assistant, worksheet, installation or export behaves incorrectly. Share the version, host, smallest fictional prompt or steps, actual behaviour and expected behaviour. Mention the impact. Include one contrasting case if you can.

For example, a two-year award that guarantees housing for year one only should trigger a renewal check. A second case with documented housing for both years should clear that specific question.

### Idea or translation

Describe who is stuck, the task and what a successful outcome looks like. For a translation, include the language, location of the text, current wording and proposed wording. One clear example is enough to start. Avoid posting a real acceptance or rejection letter.

## How feedback changes the product

| Stage | What happens |
| --- | --- |
| Triage | A maintainer checks scope, duplicates, privacy and urgency. A deadline that could be missed gets attention first. |
| Verification | A reviewer reopens the official call for the exact cycle and route, or reproduces the problem using invented data. Conflicting facts stay unresolved. |
| Change | The maintainer links a correction, test or pull request. A single outcome never changes eligibility rules automatically. |
| Review | A reviewer checks the evidence and a case where the old behaviour should remain. Automated checks run on the proposed files. |
| Resolution | The maintainer records the source, fix or reason for closing, and the release that contains a change. Installed copies need an update. |

A verified current deadline can be documented on the issue immediately. Durable official links belong in the [source index](skills/scholarhelm/references/sources.json). Date-specific claims belong in the relevant verification note. The skill must recheck the applicable call on each search. Issues are never used as an automatic training feed.

### Check a fix

Pick the matching [fictional test](eval/feedback.json) under **Kiểm thử** in the worksheet. Use the same model, tools and source snapshots for the old version (A) and the proposed change (B).

1. Start a new chat for each version and copy only the first question. Check what each answer gets right before the user has to ask again.
2. In each chat, send the same short follow-up. Check whether the next answer solves the original problem.
3. Start separate new chats for the contrasting question. A deeper search should still respect a student who wants only one award.
4. Mark each answer against the displayed criteria. If the old problem does not appear or either control fails, investigate before claiming an improvement. Try a second phrasing and keep a record of mixed results. Switching examples clears the marks.

Reviewers score the answers. The page compares the marks locally. Automated tests check the form, privacy boundaries and scoring logic. They do not grade an AI. Add a new invented case for a different verified failure. Never paste an applicant's conversation into the test library.

## Send a pull request

1. Fork the repository, create a short-lived branch and link an existing issue where useful. Documentation fixes can go straight to a pull request. For a new workflow, discuss the expected behaviour first.
2. Keep the change focused. Use English in instructions, documentation and code comments. Localised text and examples can use their target language. Use only public sources or synthetic data.
3. Add or update a test for a behaviour change. Check both the failure and a case that should remain unchanged. Rebuild the offline page if its inputs changed.
4. Open a pull request against the default branch. Complete the checklist, state what you tested and list any checks you could not run. Be kind to other contributors and give feedback on the work.

[GitHub’s guide to pull requests from forks](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request-from-a-fork)

### Where to make a change

| Topic | Files |
| --- | --- |
| Advice or consent | [Core instructions](skills/scholarhelm/SKILL.md) and the matching [reference](skills/scholarhelm/references/) |
| Discovery link | [Source index](skills/scholarhelm/references/sources.json). Use a unique lowercase ID, official name, publisher, stable HTTPS URL and actual `YYYY-MM-DD` check date. Keep entries sorted by ID. |
| Labels and folder text | [English catalogue](skills/scholarhelm/assets/locales/en.json) and [Vietnamese catalogue](skills/scholarhelm/assets/locales/vi.json). Keep the same keys, six headings and file paths. |
| New language | Add a reviewed catalogue and wire its language code into the loader, slide renderer and workspace commands. Test missing data, accents, labels and folder output. The worksheet has separate text in [web](web/). |
| Checks and local tools | [Scripts](skills/scholarhelm/scripts/), [tests](tests/) and [synthetic cases](eval/) |
| Offline page | [Template](web/template.html), [worksheet logic](web/app.js) and [Vietnamese map](web/decision.vi.svg). Edit sources and regenerate `docs/index.html`. |

If a new file must ship inside the plugin, add its exact relative path to `SKILL_FILES` in [tools/build.py](tools/build.py). Review the resulting ZIP. Never include a working folder, a profile or a private lesson log.

### Run checks locally

Use Python 3.10+ and Node.js 20+ from the project root. The checks run offline without API keys or package installation. Windows users can use `py -3` instead of `python3`.

```sh
python3 -B tools/build.py
python3 -B -m unittest discover -s tests -v
python3 -B tools/build.py --check
node tests/web.mjs
python3 -B tools/faults.py
```

The first command regenerates the worksheet, including its embedded plugin. Commit the regenerated file when it changes. The JavaScript check uses a simulated browser environment. For visual changes, also try a real browser at phone and desktop widths, in a dark-themed preview and in print view. Check links, labels, navigation, contrast and exports.

For a confirmed error in a supported eligibility or funding field, this example creates a synthetic failure and a matching control.

```sh
python3 -B tools/regression.py tuition unknown
python3 -B -m unittest discover -s tests -v
```

Review the expected outcome independently. Repeating an identical case is safe. For a different kind of failure, add a focused test. Use `python3 -B tools/regression.py --help` for supported fields. A test pass measures the tested behaviour only.

## Reuse and attribution

Submit only changes you have permission to share under the [project license](LICENSE). Link to original notices and summarise facts in your own words. Preserve [third-party attribution](THIRD_PARTY_NOTICES.md), including the notice in the diagram.
