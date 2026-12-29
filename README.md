<img src="skills/scholarhelm/assets/icon.svg" alt="" width="52" height="52">

# ScholarHelm

**Find scholarships you can afford and work out what to do first.**

Founded and authored by [Thanh Truc Huynh](https://github.com/trucht).

ScholarHelm is an open-source skill for AI assistants. Start with a single award or a funding need, at any study level and in any country. You can begin with a question. A CV, transcript and coding experience are all optional.

[Get started](INSTALL.md) · [Contribute a scholarship or fix](CONTRIBUTING.md) · [Privacy and security](SECURITY.md) · [Read the skill](skills/scholarhelm/SKILL.md)

## What would it tell me?

> I have two offers. A covers tuition. B covers tuition and housing for the first year of a two-year degree. I need living costs covered throughout. The scholarship closes on 15 February, but my department needs a nomination by 25 January. What should I do first?

**Example response using fictional details**

Ask your department for the nomination **before 25 January**. Neither offer confirms the full support you need. A leaves your living expenses open. For B, ask for written confirmation of the living allowance, second-year funding and renewal conditions before you commit.

The important distinction is between applying on time and being able to afford the offer.

## Choose a starting point

| I want to… | Start here |
| --- | --- |
| Try the approach in any chat | Copy the prompt below. No installation required. |
| Use the full skill in ChatGPT | [Import the plugin ZIP](INSTALL.md#chatgpt-on-the-web) if your workspace supports it. |
| Use it in Codex | [Install the skill folder](INSTALL.md#codex) and invoke `$scholarhelm`. |
| Work locally without an AI account | [Open the offline worksheet](INSTALL.md#offline-worksheet). The worksheet is in Vietnamese with English quick-start instructions. |

**Try this prompt**

> I want to study for a master’s in Asia. I need tuition, housing and living costs covered. Ask me up to three questions about missing details. Check current official sources for the same intake and programme. Show what each award pays, what I may need to pay up front and the earliest deadline. If you cannot verify a claim, flag it. Keep this in chat.

Pasting a prompt gives you a sample conversation. Installing the skill adds the review instructions, local tools and templates. The assistant needs web access to check current calls.

## Where it helps

- **Discovery.** Keep one award fixed and work backwards to eligible programmes, or compare awards against your minimum funding needs. Specify where you want to study separately from your citizenship.
- **Decisions.** Check programme codes, prerequisites, official notices, renewal terms and deadlines for nomination, admission and funding. Identify missing evidence and uncovered costs.
- **Preparation.** Review a transcript, choose examples for a CV, plan an essay within the provider’s rules or practise an interview. With permission, create a private application folder or a six-page offline HTML summary.
- **After a decision.** Separate stated feedback from possible explanations, then choose one improvement for the next round.

Ask in your preferred language. English and Vietnamese slide controls and application templates are included. Application drafts can follow the language required by the school.

## What stays private?

Start with broad constraints. Keep personal files, exported reports and real decision letters outside this repository. The skill asks before reading or copying private files or creating an application pack. A chat service processes what you send it. A downloaded report or ZIP is unencrypted.

ScholarHelm has no background service. Scheduled checks require a host with scheduling support and your approval. The offline page cannot search live calls, submit an application or send feedback. No search guarantees complete coverage or predicts your odds of winning.

## Help improve ScholarHelm

No coding required. Open **Issues → New issue** and choose a form. Reports in English or Vietnamese are welcome.

| What you noticed | What to share |
| --- | --- |
| A missing award or changed rule | **Scholarship update** with an official public URL, intake, route and the exact change |
| Advice that could mislead someone | **Bug or incorrect advice** with a fictional example, observed answer and expected answer |
| A confusing step or missing language | **Idea or translation** with a concrete example of the improvement |

Please keep private cases out of public issues. [Report sensitive problems privately](SECURITY.md). Maintainers verify scholarship tips against the issuer before changing guidance. A confirmed failure should become a test with a matching case that still works.

Developers can start with the [contribution guide](CONTRIBUTING.md), [automated tests](tests/) and [evaluation notes](eval/pilot.md). The [source index](skills/scholarhelm/references/sources.json) contains discovery links. Always check the current notice for the exact intake.

## Project status

Preview. The [installation guide](INSTALL.md) includes a test that needs no personal information. See [release checks](MAINTAINERS.md) for known gaps, manual testing and packaging.

[MIT license](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)
