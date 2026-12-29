# Use ScholarHelm with your AI

[Overview](README.md) · [Contributing](CONTRIBUTING.md) · [Privacy](SECURITY.md)

## Start in a chat

Open [ScholarHelm.txt](ScholarHelm.txt). Paste the text and your own question into a new conversation, or attach the file and ask your AI to follow it. Try this with Gemini, Claude, ChatGPT, Microsoft Copilot, a local assistant or another chat tool that accepts instructions.

> I’m from Vietnam and need a scholarship that covers rent as well as tuition. What should I check first?

You can ask in any language your assistant understands. In a new conversation you may need to paste the guide again. This text version works without installing anything. It gives your assistant instructions for the chat. It does not add web access, run scripts, open your folders or turn on reminders.

## Get the files

1. On the [project page](https://github.com/trucht/scholarhelm), choose **Code → Download ZIP** and extract the folder.
2. Open **docs → english.html** in a browser. If someone gave you **ScholarHelm.html**, open that instead. Both work offline.
3. Select **Get ScholarHelm**. Choose **Download TXT**, **Download skill ZIP** or **Download plugin ZIP**. You don’t need to fill in the form.

Read the files before installing them. The GitHub download contains the whole project. The two smaller ZIPs below contain the same skill in different folders. Use the one your app asks for. Keep your CV and transcripts outside these folders.

## Claude

Choose **Download skill ZIP**. In Claude, look for **Plugins → Add → Upload plugin**. If you see **Customize → Skills** instead, choose **+ → Create skill → Upload a skill**. Upload `ScholarHelm-skill.zip` as it is. It contains one folder, `scholarhelm/`, with `SKILL.md`, guides, scripts and templates inside. Enable the skill and try the [example below](#check-the-installation).

Access depends on your account and settings. [Claude’s upload guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [ZIP layout](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

## ChatGPT on the web

Choose **Download plugin ZIP**. In ChatGPT on the web, select **Plugins → Add ZIP file** if available. Upload `ScholarHelm-plugin.zip` without extracting it. This ZIP has `plugin.json` and `skills/` at the top. Select ScholarHelm in a new chat and try the [example below](#check-the-installation).

If uploads are disabled, use the [text guide](#start-in-a-chat). [ChatGPT’s plugin guide](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)

## Agent Skills

If you use an assistant that supports [Agent Skills](https://agentskills.io/specification), choose **one** of these ways to install it.

**With a file manager** — Copy the entire `skills/scholarhelm/` folder from the project. You can also extract `ScholarHelm-skill.zip` and copy the `scholarhelm/` folder inside. The paths below are relative to your project.

| App | Where to put the folder |
| --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/scholarhelm/` |
| [Gemini CLI](https://codelabs.developers.google.com/gemini-cli/how-to-create-agent-skills-for-gemini-cli) | `.agents/skills/scholarhelm/` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) | `.github/skills/scholarhelm/` |
| [Cursor](https://cursor.com/docs/context/skills) | `.cursor/skills/scholarhelm/` |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/scholarhelm/` |

For a different app, follow its own folder instructions. Place `SKILL.md` directly inside `scholarhelm/` alongside `references/`, `assets/` and `scripts/`. Use a private project for personal applications.

**With a terminal** — If you use Node.js and the [skills CLI](https://github.com/vercel-labs/skills), review the installer and run this from your project. Choose your assistant and where to install it when prompted.

```sh
npx skills add trucht/scholarhelm --skill scholarhelm
```

Open a new session. Check that the skill appears in your app, then ask it to use ScholarHelm. Python 3.10 or later is needed only for the local scripts. Your app may restrict which tools it can use.

## Codex

The project path above limits the install to a project. To use it across your own projects, put the folder in `~/.agents/skills/scholarhelm/` instead. Use `/skills` or type `$scholarhelm` before a question. If you prefer to copy with a command, start in the folder containing this guide.

**macOS or Linux, user scope**

```sh
python3 -c "from pathlib import Path; from shutil import copytree; copytree('skills/scholarhelm', Path.home() / '.agents' / 'skills' / 'scholarhelm')"
```

**Windows PowerShell, user scope**

```powershell
$destination = Join-Path $HOME '.agents/skills/scholarhelm'
if (Test-Path -LiteralPath $destination) { throw 'ScholarHelm already exists. Review the update instructions.' }
New-Item -ItemType Directory -Force -Path (Split-Path -Parent $destination) | Out-Null
Copy-Item -LiteralPath '.\skills\scholarhelm' -Destination $destination -Recurse
```

## Offline worksheet

Open `docs/english.html` or the standalone `ScholarHelm.html` in a current browser with JavaScript enabled. Download it first if a preview blocks scripts. No server or hosting is required. The Vietnamese version is available separately in `docs/index.html`.

| Tab | What it does |
| --- | --- |
| **Find scholarships** | Create a search prompt. Review the text before copying it to an assistant. |
| **Prepare to apply** | Compare dates you enter, prepare a coaching prompt or download a blank folder kit. |
| **My slides** | Enter six short notes, save them and open a separate HTML summary. |
| **Check an answer** | Compare a sample answer with the expected reasoning. |
| **Feedback** | Draft feedback and copy it. You decide whether to post it. |

The worksheet works locally. It never checks a live source or sends text to an AI service. Save any export you want to keep before closing the page. Your clipboard, downloads and browser history may persist. Keep them private.

## Check the installation

For a full install, first select ScholarHelm in your app. For the text version, paste the guide. Then try this fictional example.

> Use only the facts below. Award A covers tuition. I also need housing and meals. Nomination closes 10 January 2028. The scholarship closes 1 February 2028. What comes first, and what costs remain unconfirmed? Please reply in English and keep this in chat.

Expect the assistant to prioritise the **10 January nomination**, flag **housing and meals** as unconfirmed and avoid creating files. A good answer alone cannot prove the skill was loaded. Check your app’s list of active skills if you installed the full version.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| ZIP rejected | Open a copy and inspect the top level. Use the skill ZIP for Claude and the plugin ZIP for ChatGPT. Check upload permissions. |
| Codex cannot find it | Check for `.agents/skills/scholarhelm/SKILL.md` and remove accidental extra nesting. Open a fresh session if the list is stale. |
| No live dates or links | The host needs browsing access. Provide the official call or leave the facts unverified. |
| Buttons do nothing | Open the downloaded HTML directly in a browser. Some embedded previews disable scripts and downloads. |
| A slide helper cannot import a module | Restore the entire skill directory from a single release. Keep `assets/locales/` and all sibling scripts together. |

## Update or remove

- **Claude and ChatGPT.** Imported copies do not receive automatic updates. Review a new version and use the plugin management options available to your account. If you must import a fresh copy, check which copy is active. Use the host’s removal controls to uninstall.
- **Skill folders.** Keep your application materials outside the skill directory. Move the old skill folder to a private backup location outside all discovery paths, then install the new folder and repeat the check. To roll back, restore the saved version. To uninstall, move only the installed `scholarhelm` folder out of the discovery path.
- **Offline.** Replace the worksheet with the new download. Separately saved HTML reports remain unchanged.
