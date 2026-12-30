# <img src="skills/scholarhelm/assets/icon.svg" alt="" width="32" height="32"> ScholarHelm

[![Available on skills.sh](https://img.shields.io/badge/Available_on-skills.sh-174737?style=flat)](https://www.skills.sh/trucht/scholarhelm/scholarhelm)

**Find scholarships, universities and degrees that fit your background and goals.**

ScholarHelm is an open-source skill for your AI assistant. Start with what you know, even if you haven’t picked a school or a subject yet. Together, you can build a shortlist, check where your application needs work and plan what to do next.

## Try it in your chat

1. Paste the contents of [the chat guide](ScholarHelm.txt) into your AI chat. If you’ve already installed ScholarHelm, select it instead.
2. Ask a question in your own language. Here’s how Minh started.

> I’m from Vietnam and I want a fully funded master’s in Asia. I haven’t picked a university yet. Where should I start?

Your assistant will ask one question at a time. You can start without a CV or transcript. For up-to-date requirements, use an assistant with web access or share the official announcement.

**Already have a scholarship in mind?** Give your assistant the name or link and ask which degrees it funds and how they match your background.

## How Minh narrowed the search

Minh studies computer science and helps a grocery store predict how much stock to order. That project gave Minh a way to choose between degrees. Could the coursework help a shop owner decide what to buy next week?

Minh wanted to build something a shop could use, so two applied programmes stood out.

![Minh’s shortlist pairs Data Science and AI at AIT in Thailand with the King’s Scholarship, and Applied AI at NDHU in Taiwan with TaiwanICDF.](docs/images/awards.png)

The two numbers on the slide mean different things. The **King’s Scholarship** figure is the value of a 22-month package. The **TaiwanICDF** figure is a monthly living allowance, with tuition and housing covered separately.

Each recommendation names the scholarship and gives you funding details and the application deadline. You’ll see **how much the award pays, what it covers and what you’d pay yourself**. ScholarHelm flags missing details and points you to the official sources.

**Minh’s next step** was to test the forecast against a simple rule. What if the shop just ordered the same amount as last week? One chart comparing the two would give Minh a concrete result to discuss in an interview.

[Read Minh’s conversation, deadlines and sources →](examples/minh.md)

*Minh is fictional. The example uses real programmes checked on 29 December 2026. Check the current rules before applying.*

## What can I ask next?

| If you want to… | Try asking… |
| --- | --- |
| Find overlooked funding | “Which companies fund students in my field? Are there awards for people from my country?” |
| Check your fit | “Which prerequisites does my transcript cover? What’s missing?” |
| Plan your applications | “Put the nomination, admission and scholarship deadlines on one timeline.” |
| Improve your CV or essay | “Which claim needs a better example?” |
| Practise an interview | “Ask me one question at a time about my project.” |
| Learn from a rejection | “What can we tell from this feedback, and what’s still a guess?” |

If the suggestions miss the mark, say what feels off in the same chat. “Keep my budget and countries, but look for more hands-on programmes” is enough.

### Save your plan

Ask “Can you turn my shortlist and next steps into slides?” If your assistant can create files, it can make an optional HTML summary with your permission. Open it offline or print it as a PDF.

<details>
<summary>Preview the last slide of Minh’s plan</summary>

![Minh’s plan for testing the forecast and preparing an interview chart.](docs/images/action.png)

[Download Minh’s six slides](https://github.com/trucht/scholarhelm/raw/refs/heads/main/examples/minh.html) and open the file in your browser.

</details>

### Get alerts

If your assistant supports private scheduled searches and notifications, review your filters and opt in to daily checks. You’ll hear about verified new matches or important changes to funding, deadlines or eligibility. Say “Stop ScholarHelm alerts” to pause.

[How alerts work](radar/review.md#one-time-opt-in) · [How Radar checks public sources](radar/README.md)

## Install ScholarHelm

For assistants that support the skills CLI, run this in your terminal.

```sh
npx skills add trucht/scholarhelm --skill scholarhelm
```

Prefer to upload a file? [Choose the right ZIP for your assistant](INSTALL.md#get-the-files). Keep personal documents outside the installation folder.

[Installation guide](INSTALL.md) · [Get updates](INSTALL.md#get-updates) · [Release notes](CHANGELOG.md)

## Help improve ScholarHelm

What did you have to ask twice? Tell us what the first answer missed and whether the next one helped. One sentence in English or Vietnamese is enough.

[Quick feedback](https://github.com/trucht/scholarhelm/issues/new?template=04-feedback.yml) · [Scholarship update](https://github.com/trucht/scholarhelm/issues/new?template=01-scholarship.yml) · [Bug or incorrect advice](https://github.com/trucht/scholarhelm/issues/new?template=02-bug.yml) · [Idea or translation](https://github.com/trucht/scholarhelm/issues/new?template=03-idea.yml)

GitHub issues are public. Use made-up examples and leave out private documents. [See how feedback becomes a test](CONTRIBUTING.md#check-a-fix) · [What the tests tell us](eval/pilot.md)

---

Made with 💚 by [Truc Huynh](https://github.com/trucht)

[Contribute](CONTRIBUTING.md) · [Read the skill](skills/scholarhelm/SKILL.md) · [Privacy](SECURITY.md) · [MIT license](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)
