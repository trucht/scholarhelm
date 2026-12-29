# <img src="skills/scholarhelm/assets/icon.svg" alt="" width="32" height="32"> ScholarHelm

**Find scholarships, schools and programmes that fit you.**

You can start with “I want to study abroad, but I don’t know where.” Tell ScholarHelm what you enjoy, what you’ve studied or something you’ve worked on. It helps you build a shortlist, see what’s strong in your application and plan what to do next.

Ask in your own language. You don’t need a CV, a transcript or any coding experience.

[Try it in your chat](#try-it-in-your-chat) · [See the worksheet](#try-the-offline-worksheet) · [Install the skill](INSTALL.md) · [Give feedback](https://github.com/trucht/scholarhelm/issues/new/choose)

## Try it in your chat

1. Open [ScholarHelm.txt](ScholarHelm.txt) and copy the text.
2. Paste it into your usual AI chat, or attach the file if your app allows it.
3. Ask your own question or try this one.

> I’m a Vietnamese computer science student. I’ve been helping a grocery store predict how much stock to order. I want a fully funded master’s in Asia, but I haven’t picked a university yet. Where should I start?

Already have a scholarship in mind? Share its name to find out which schools and programmes it covers and how they fit your background.

For current details, your AI needs web access or the official notice. Check the requirements with both the school and the scholarship provider before you apply.

## Meet Minh

Minh wants to help small shops decide what to order each week. That one detail helps narrow down what to study and where to apply.

[![Minh compares applied data science at AIT, AI at National Dong Hwa University and computer science at KAUST, then gets a plan for the next two months.](docs/images/minh.jpg)](examples/minh.md)

[Read the full conversation, dates and sources](examples/minh.md). Minh is fictional. The programmes are real and the details were checked on 29 December 2026.

## Where does it look?

[ScholarHelm Radar](radar/README.md) checks selected public pages every six hours and flags changes for review. The assistant checks universities and scholarship providers. It also follows clues from your background.

- **Your projects.** Minh’s work with a grocery store leads to retail, logistics, research groups and companies that fund students in those fields.
- **Your citizenship.** A Vietnamese applicant can look into awards for Vietnamese students, agreements between countries and local nomination deadlines. Where you live can open up other options.
- **Your school.** A department may have partner universities, alumni funds or a professor looking for a research assistant.

You’ll see what’s been checked and which leads still need work. Internships and short courses are listed separately from funding for a degree.

## Try the offline worksheet

Prefer filling in a few fields? [Download the HTML worksheet](https://github.com/trucht/scholarhelm/raw/refs/heads/main/docs/index.html) and open it in your browser. No setup needed.

Here’s Minh’s search in the Vietnamese worksheet. Choose **Tạo yêu cầu tư vấn** to turn your answers into a question. Read it over, then paste it into your AI chat. The worksheet works offline and only you decide what to share.

[![ScholarHelm’s Vietnamese worksheet with Minh’s goal of a fully funded data science master’s in Asia and the option to search more deeply.](docs/images/worksheet.png)](docs/images/worksheet.png)

You can also compare deadlines, make a six-slide summary or use **Góp ý** to draft feedback. [See the English guide to each tab](INSTALL.md#offline-worksheet).

## Didn’t get what you needed?

Say what felt off in the same chat. A few words are enough.

> Still too academic. I want to build something a shop can use.

ScholarHelm keeps Minh’s goal of a fully funded master’s in Asia, moves the two hands-on options to the top and suggests a way to test the project in a shop. You can also say “look beyond the usual scholarships”, “check that deadline again” or “just give me the next step”.

## What else can I ask?

- “I like both design and computer science. Which programmes should I look into?”
- “What costs will I have in my second year?”
- “Which project should I put first on my CV?”
- “Can we practise one interview question at a time?”
- “I didn’t get the scholarship. What can I learn from this feedback?”

## Want the full skill?

The text guide works one chat at a time. The full skill adds guides, templates and tools. Which tools you can use depends on your app.

- [Claude and ChatGPT](INSTALL.md#get-the-files) · Choose the right ZIP for your app.
- [Codex, Claude Code, Gemini CLI, Copilot and Cursor](INSTALL.md#agent-skills) · Install the skill folder.
- [Offline worksheet](INSTALL.md#offline-worksheet) · Compare dates and make slides on your computer.

## Get private alerts

After your first search, ScholarHelm can ask whether you want updates. Check the filters and say **yes**. On supported apps, your assistant sets up daily checks around 8 a.m. in your time zone. Each person uses their own account.

You’ll hear about new matches or important changes to deadlines, eligibility and funding. Say **“Stop ScholarHelm alerts”** to pause. [How alerts work](radar/review.md#one-time-opt-in)

ScholarHelm can’t predict your chances. The offline worksheet helps you write a request. Your AI app needs private scheduled web searches and notifications to deliver it.

## Help someone else

[Choose a feedback form](https://github.com/trucht/scholarhelm/issues/new/choose). You can write in English or Vietnamese.

- [**Quick feedback**](https://github.com/trucht/scholarhelm/issues/new?template=04-feedback.yml) — one sentence about what you had to ask again and whether the next reply helped.
- **Scholarship update** — share the official link and what changed.
- **Bug or incorrect advice** — share a made-up example. If you had to ask twice, tell us what the first answer missed and whether the next one helped.
- **Idea or translation** — tell us what would make things easier.

We turn recurring problems into [fictional tests](eval/feedback.json). For example, a broader search should find company funding while still respecting someone who only wants one award. [See how we check a fix](CONTRIBUTING.md#check-a-fix).

Keep private documents out of public posts and remove personal details before sharing examples. [Privacy tips](SECURITY.md)

---

Made with 💚 by [Truc Huynh](https://github.com/trucht)

[Contribute](CONTRIBUTING.md) · [Read the skill](skills/scholarhelm/SKILL.md) · [Tests](tests/) · [MIT license](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)
