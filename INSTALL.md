# Use ScholarHelm with your AI

[Overview](README.md) · [Contributing](CONTRIBUTING.md) · [Privacy](SECURITY.md)

## Start in a chat

Open [ScholarHelm.txt](ScholarHelm.txt). Paste the text and your own question into a new conversation, or attach the file and ask your AI to follow it. Try this with Gemini, Claude, ChatGPT, Microsoft Copilot, a local assistant or another chat tool that accepts instructions.

> I’m from Vietnam and need a scholarship that covers rent as well as tuition. What should I check first?

You can ask in any language your assistant understands. In a new conversation you may need to paste the guide again. This text version works without installing anything. It gives your assistant instructions for the chat. It does not add web access, run scripts, open your folders or turn on reminders.

## Get the files

You can start with the [chat guide](ScholarHelm.txt) alone. If your app accepts uploads, download the matching ZIP directly and leave it zipped.

- [Download skill ZIP](https://github.com/trucht/scholarhelm/raw/refs/heads/main/packages/ScholarHelm-skill.zip) for skill uploads.
- [Download plugin ZIP](https://github.com/trucht/scholarhelm/raw/refs/heads/main/packages/ScholarHelm-plugin.zip) for plugin uploads.

Keep personal documents outside the installation folder.

## Claude

In Claude, look for **Plugins → Add → Upload plugin**. If you see **Customize → Skills** instead, choose **+ → Create skill → Upload a skill**. Upload `ScholarHelm-skill.zip` as it is. It contains one folder, `scholarhelm/`, with `SKILL.md`, guides, scripts and templates inside. Enable the skill and try the [example below](#check-the-installation).

Access depends on your account and settings. [Claude’s upload guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [ZIP layout](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

## ChatGPT on the web

In ChatGPT on the web, select **Plugins → Add ZIP file** if available. Upload `ScholarHelm-plugin.zip` without extracting it. This ZIP has `plugin.json` and `skills/` at the top. Select ScholarHelm in a new chat and try the [example below](#check-the-installation).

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

## Optional summary

Ask your assistant to summarise the conversation. If you want a file, confirm the content and destination. The assistant can fill in the slides from the conversation when file tools are available. Open the finished report locally. Keep it private. Advice and follow-ups stay in chat.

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

## Get updates

Already using ScholarHelm? Check how you installed it first. Keep private files outside the skill folder. Leave the old copy available until the replacement passes the [installation check](#check-the-installation), then disable the duplicate. Check any existing reminders separately. A saved prompt in an old reminder does not change when the skill updates.

### ChatGPT workspace

If your workspace supports [GitHub marketplace sync](https://help.openai.com/en/articles/20001504), ask an admin to import `https://github.com/trucht/scholarhelm` in **Admin console → Plugins → Marketplaces**. Use branch `main` and leave Path empty. Review the import, installation policy and daily sync setting. Where available, move an existing workspace plugin to GitHub management. An independently uploaded ZIP does not switch channels by itself.

### Claude Code

Run these commands in Claude Code once.

```text
/plugin marketplace add trucht/scholarhelm
/plugin install scholarhelm@scholarhelm-tools
```

Open `/plugin`, select **Marketplaces**, choose **scholarhelm-tools** and enable auto-update. Restart or reload plugins to pick up changes. [Claude Code updates](https://code.claude.com/docs/en/plugins/install)

### Codex CLI

```sh
codex plugin marketplace add trucht/scholarhelm
codex plugin add scholarhelm@scholarhelm-tools
```

Use `codex plugin marketplace upgrade scholarhelm-tools` to refresh the catalogue. Check the installed version separately. Refresh behaviour depends on your client.

### Skills CLI

For an existing install tracked by the [skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md), run the following from the original project. Replace `-p` with `-g` for global installs.

```sh
npx skills check scholarhelm -p --source trucht/scholarhelm
npx skills update scholarhelm -p --source trucht/scholarhelm
```

For unattended updates, only if you trust future changes, schedule the second command with `-y` using a trusted local CLI in the same project. Remove that scheduled command to stop. Never run a general update across all skills by mistake.

### ZIP and text copies

Ask “Check my ScholarHelm version” in a chat with web access from 0.7.0 onward. Older copies can check [published versions](https://github.com/trucht/scholarhelm/releases) manually. In ChatGPT use **Upload new version** on the existing plugin where available. Otherwise use the matching package or paste the new text in a new chat. A version check cannot change installed files.

### Roll back

Disable automatic sync first. Use the host’s version history or an earlier verified package from [Releases](https://github.com/trucht/scholarhelm/releases). If your host supports it, pin the marketplace to a known good tag. Resume updates when a fix is ready. Restoring a package cannot restore personal documents.

## Update or remove

- **Claude and ChatGPT.** Imported copies do not receive automatic updates. Review a new version and use the plugin management options available to your account. If you must import a fresh copy, check which copy is active. Use the host’s removal controls to uninstall.
- **Skill folders.** Keep your application materials outside the skill directory. Move the old skill folder to a private backup location outside all discovery paths, then install the new folder and repeat the check. To roll back, restore the saved version. To uninstall, move only the installed `scholarhelm` folder out of the discovery path.
- **Reports.** Previously saved summaries stay on your device.
