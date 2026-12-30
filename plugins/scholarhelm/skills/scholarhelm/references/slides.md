# Private offline HTML summaries

Only after consent to create and deliver the file, use this for an explicit request for slides, a downloadable personal recap, or a full personal profile review with enough information. For an approved deck, provide the file with a short recommendation. Avoid producing files for unrelated messages or silent alerts. Use the applicant's language.

Use the existing conversation. Never ask the applicant to fill a form, provide JSON, re-enter answers or open a page to continue. Show advice in chat first. Leave missing facts unconfirmed. If file creation is unavailable, return the summary in chat.

For every scholarship recommendation, even in shortlists, alerts and HTML, show each award separately: official name, funding amount (currency, basis and duration), coverage, out-of-pocket costs and deadline. Mark unknowns explicitly. Never assume zero. Use one labelled block per award in the options field. For long lists, split into legible slides or add a table to the report. Never truncate the five fields to fit. Include sources and dates checked.

1. Build six short fields from supplied and verified facts. Use a topic instead of a person's name. Include a study goal and intake, one relevant strength with evidence, verified opportunities with source and date, remaining costs, outstanding checks, and the earliest action with deadline. Label unconfirmed details in the text. Do not infer personal details or include identifiers, confidential documents, grades or private links by default. If no options have been verified, state that. Do not send data to an external site.
For recommendations pass an `awards` array to the slide renderer, one object per award with `name`, `amount`, `coverage`, `self_pay`, `deadline` as text or null. Include the school and programme with the award name. For non-English reports pass translated `award_labels` in this order and an `unknown` marker. Reserve `options` for sources and verification dates. Avoid repeating the same details. For a long shortlist use the custom layout below.

2. When local files are supported, put a JSON object with these keys in a private temporary file. Use plain text. Keep values concise, preferably under 250 characters each. Do not pass user text in shell commands. Example keys and types:

```json
{"lang":"en","goal":"…","strength":"…","options":"…","cost":"…","gaps":"…","action":"…"}
```

3. Run `python3 scripts/make_slides.py INPUT.json NEW.html` from the skill directory. The offline layout uses system fonts and an original bamboo motif. Set `lang` explicitly. English and Vietnamese labels are bundled as `en` and `vi`. For other languages provide six translated headings in `labels` and a translated `ui` object with `title`, `prev`, `next`, `print` and `missing`. Keep all six content fields in the requested language. The generator checks the template's solid text colours and rejects generic theme selectors before writing. Read the output, check the facts, open questions and deadline against evidence, verify privacy, and return the single HTML file via the host's private file workflow. Never push an applicant's file to a public repository or enable a public link. A downloaded copy is readable by anyone who receives it.
4. Open locally only when requested and the host supports it. Otherwise give the download and explain how to open it with a browser. Use the arrow keys or onscreen buttons. Printing all pages also works without JavaScript. If code or download tools are unavailable, give six labelled sections ready to paste into the offline form. Do not claim a file was created or opened.

## Check customised layouts

Run `python3 scripts/check_contrast.py FINAL.html --custom` on any customised local HTML before delivery. This check only catches generic host theme selectors. Keep light text inside a uniquely named card with a dark background. Check the rendered result on a phone and desktop width with and without a dark ancestor class. Verify headings, bold text, links, controls and captions against their actual backgrounds. Aim for at least 4.5 to 1 for every text size. Check printing without background colours. Repair any failures and retest. If a browser is unavailable, describe the limits of the checks. Never send private content to a remote tester.
