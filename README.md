# <img src="skills/scholarhelm/assets/icon.svg" alt="" width="32" height="32"> ScholarHelm

**Find scholarships, schools and fields of study that fit you.**

ScholarHelm is an open-source guide you can use in your AI chat. Tell it what you’ve studied, what you enjoy or what you hope to do after graduation. It helps you build a shortlist, spot gaps in your application and decide what to do this week.

[Try it in your chat](#try-it-in-your-chat) · [Install the skill](INSTALL.md) · [Get updates](INSTALL.md#get-updates) · [See a full example](examples/minh.md)

## Try it in your chat

Open the AI chat you already use. If you’ve installed ScholarHelm, select it there. Otherwise, paste [the short guide](ScholarHelm.txt) into the chat first. Then try a question like Minh’s.

> I’m a Vietnamese computer science student helping a grocery store decide how much stock to order. I want a fully funded master’s in Asia, but I haven’t picked a school. Where should I start?

You can start with less. Your assistant will ask about missing details one at a time. There’s no separate ScholarHelm app to open.

Use any language your assistant understands. You can start without a CV or transcript. If you already have one scholarship in mind, share its name and ask which degrees it covers.

Each recommendation includes the scholarship name, funding amount, what it covers, what you may need to pay and the application deadline. If a figure or date is missing, your assistant should say so and point you to the source.

For current dates and requirements, use an assistant with web access or share the official notice.

## How Minh went from three schools to two

The grocery project gave us a clue about what to study. Minh wanted to help shop owners decide what to order, so we started with **applied data science**.

| School | Programme and funding to check | What Minh needs to find out |
| --- | --- | --- |
| AIT, Thailand | Data Science and AI · King’s Scholarship | Can I apply before I graduate? |
| National Dong Hwa University, Taiwan | Applied AI · TaiwanICDF | When do I need to submit each of the two applications? |
| KAUST, Saudi Arabia | Computer Science · KAUST Fellowship | Who could be my third referee? |

Then Minh said something that changed the shortlist.

> Still too academic. I want to build something a shop can use.

We kept AIT and National Dong Hwa on the list and set KAUST aside for now. Minh could ask both schools about working with a local shop.

**This week’s task** was to pick one product and compare two ways to order it. Would Minh’s forecast beat simply ordering the same amount as last week? That gives Minh something concrete to discuss in an interview.

<details>
<summary>See the last slide of Minh’s plan</summary>

![Minh’s next step is to compare two forecasts on unseen weeks, include a holiday and bring a chart to the interview.](docs/images/action.png)

[Save the sample slides](https://github.com/trucht/scholarhelm/raw/refs/heads/main/examples/minh.html) and open the file in your browser. Use the arrow keys to move between slides. You can also print the plan or save a PDF.

</details>

[Read Minh’s conversation, application calendar and official sources →](examples/minh.md)

Minh is fictional. The example uses real programmes checked on 29 December 2026. Confirm the current requirements with the school and scholarship provider before applying.

## Where else could I look?

A useful search can start with a detail you might leave off a form.

- **Your citizenship.** Minh’s search included a scholarship for Vietnamese students in Singapore. Its return-to-work requirement could affect Minh’s plans.
- **Your project.** Retail forecasting led to companies, labs and industry partnerships. A company that funded a student last year is worth checking again. A new award still needs confirmation.
- **Your school.** Ask about partner universities and department nominations. Your school may need your documents weeks before the scholarship deadline.

ScholarHelm keeps internships and short courses separate from degree funding. Ask what’s been checked, what’s still uncertain and where to look next.

## Once you have a shortlist

| When you’re thinking… | Try asking… |
| --- | --- |
| Am I a good fit? | “Which courses on my transcript meet the prerequisites? What’s missing?” |
| Can I afford it? | “Does the award cover housing and living costs for the whole degree?” |
| What comes first? | “Put the nomination, school and scholarship deadlines on one timeline.” |
| How do I make my case? | “Review my CV and tell me which claim needs stronger evidence.” |
| I have an interview. | “Ask me one question at a time about my project.” |
| I got a rejection. | “What does this feedback actually tell me? What can I improve?” |

You can ask for a fresh search in the same chat. Try “Keep my budget and country choices, but look for company funding too.”

## Get private alerts

After your first search, review the filters and say **yes** if you want updates. On apps that support private scheduled web searches and notifications, your assistant can set up daily checks around 8 a.m. local time. You can say **“Stop ScholarHelm alerts”** to pause.

You’ll hear about verified new matches or important changes to deadlines, eligibility or funding. [How alerts work](radar/review.md#one-time-opt-in)

[ScholarHelm Radar](radar/README.md) separately checks a small set of public pages every six hours. It flags changes for review. It has no access to your profile.

## Can I keep my plan?

Ask in the same chat, “Can you turn what we discussed into a visual summary?” If your assistant can create files, it can use your answers to make a private HTML report with your permission. Open it offline whenever you like. You can also keep the whole plan in chat.

Minh has two scholarships to explore. Neither has been awarded yet.

| Scholarship | Published funding | What the figure means |
| --- | --- | --- |
| [King’s Scholarship at AIT](https://ait.ac.th/financial/royal-thai-government-scholarships/) | About THB 1.1 million over 22 months | Total value including tuition, campus housing and living support |
| [TaiwanICDF at NDHU](https://www.icdf.org.tw/wSite/ct?ctNode=31280&mp=2&xItem=5166) | NT$18,000 per month | Living allowance alone. Eligible tuition, fees, housing, insurance and airfare are covered separately. |

Here’s how the two awards appear in Minh’s optional HTML report.

![The King’s Scholarship covers a 22-month package at AIT. TaiwanICDF lists a monthly allowance at NDHU.](docs/images/awards.png)

[Get the skill or plugin ZIP](INSTALL.md#get-the-files) · [Install the skill folder](INSTALL.md#agent-skills)

## Already using ScholarHelm?

[Set up managed updates](INSTALL.md#get-updates) in a supported ChatGPT workspace or Claude Code. If you use a ZIP or the chat guide, check the [release notes](CHANGELOG.md) before updating. Keep your application documents outside the installation folder.

## Help improve ScholarHelm

What did you have to ask twice? Tell us what the first answer missed and whether the next one helped. One sentence in English or Vietnamese is enough.

[Quick feedback](https://github.com/trucht/scholarhelm/issues/new?template=04-feedback.yml) · [Scholarship update](https://github.com/trucht/scholarhelm/issues/new?template=01-scholarship.yml) · [Bug or incorrect advice](https://github.com/trucht/scholarhelm/issues/new?template=02-bug.yml) · [Idea or translation](https://github.com/trucht/scholarhelm/issues/new?template=03-idea.yml)

GitHub issues are public. Use made-up examples and leave out private documents. [See how feedback becomes a test](CONTRIBUTING.md#check-a-fix) · [What the tests tell us](eval/pilot.md)

---

Made with 💚 by [Truc Huynh](https://github.com/trucht)

[Contribute](CONTRIBUTING.md) · [Read the skill](skills/scholarhelm/SKILL.md) · [Privacy](SECURITY.md) · [MIT license](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)
