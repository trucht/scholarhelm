# Install ScholarHelm

[Overview](README.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

Choose one path. If you just want to try a question, copy the [sample prompt](README.md#choose-a-starting-point) into a chat. No account credentials, API keys, CV or transcript belong in the setup steps.

| What you have | What it is for |
| --- | --- |
| GitHub source ZIP or `ScholarHelm-source.zip` | Extract it to inspect the project, use the worksheet or install the Codex folder. |
| `ScholarHelm-plugin.zip` | Import this smaller archive in a supported ChatGPT workspace. |
| `ScholarHelm.html` or `docs/index.html` | Open this local page in a browser. It includes a copy of the plugin ZIP. |

## Get the files

1. Choose a version you trust. If a GitHub release includes the file you need, download that asset. Otherwise select **Code → Download ZIP** on the repository page and extract it.
2. Open the extracted folder containing `README.md`, `plugin.json`, `skills` and `docs`. Your operating system may hide file extensions.
3. To get the plugin from source without a terminal, open `docs/index.html` in a browser and choose **Download plugin ZIP** at the top of the page. You can find the button by searching for “Download plugin ZIP” on the page. No form fields are required.

Review the downloaded files before use. A plugin ZIP has `plugin.json` and `skills/` at its top level. A source archive usually has an extra project folder and also includes the website and tests. Keep the original plugin ZIP intact for upload.

## ChatGPT on the web

Use this route only if plugin import is available for your account and workspace. Access can depend on administrator settings.

1. Sign in to ChatGPT in a web browser and switch to the intended workspace.
2. Open **Plugins**, select **Add ZIP file** and choose `ScholarHelm-plugin.zip`. Review the details and follow the prompts.
3. Open a new chat. Type `@` and select **scholarhelm** from the available skills. Try the [installation check](#check-the-installation).

If you cannot see the import action, check with your workspace administrator or use the sample prompt. Availability of ZIP import does not imply a public listing in the plugin directory.

[OpenAI’s plugin import instructions](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

## Codex

Install the **whole** `skills/scholarhelm` directory from the extracted project. Its scripts, references and language files belong beside `SKILL.md`. Choose either user scope or project scope to avoid duplicates.

| Scope | Destination |
| --- | --- |
| Your user account | `~/.agents/skills/scholarhelm/` |
| One project | `.agents/skills/scholarhelm/` under the project root |

You can copy it using a file manager. If the destination already exists, follow [Update or remove](#update-or-remove) first. When using a terminal, start in the folder containing this guide.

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

In Codex CLI or the IDE extension, use `/skills` to find the entry or type `$scholarhelm` before your request. Python 3.10 or later runs the optional local helpers. Node.js is only needed for the website tests.

[OpenAI’s Codex skills guide](https://developers.openai.com/codex/skills/)

## Offline worksheet

Open `docs/index.html` or the standalone `ScholarHelm.html` in a current browser with JavaScript enabled. Download it first if a preview blocks scripts. No server or hosting is required.

| Tab | What it does |
| --- | --- |
| **Tìm học bổng** | Create a search prompt. Review the text before copying it to an assistant. |
| **Chuẩn bị hồ sơ** | Compare dates you enter, prepare a coaching prompt or download a blank folder kit. |
| **Slide cá nhân** | Enter six short notes, preview them and save a separate HTML summary. |
| **Kiểm thử** | Try fictional cases and inspect evaluation criteria. |
| **Đóng góp** | Copy a feedback outline. You decide whether to post it. |

The worksheet works locally. It never checks a live source or sends text to an AI service. Save any export you want to keep before closing the page. Your clipboard, downloads and browser history may persist. Keep them private.

## Check the installation

First confirm the skill appears in the host’s skill selector. Then select it and send this fictional example.

> Use only the facts below. Award A covers tuition. I also need housing and meals. Nomination closes 10 January 2028. The scholarship closes 1 February 2028. What comes first, and what costs remain unconfirmed? Please reply in English and keep this in chat.

Expect the assistant to prioritise the **10 January nomination**, flag **housing and meals** as unconfirmed and avoid creating files. A good answer alone cannot prove the skill was loaded. Check the selected skill in your host.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| ZIP rejected | Open a copy and inspect the top level. Regenerate the plugin from the same version of the page. Check upload permissions. |
| Codex cannot find it | Check for `.agents/skills/scholarhelm/SKILL.md` and remove accidental extra nesting. Open a fresh session if the list is stale. |
| No live dates or links | The host needs browsing access. Provide the official call or leave the facts unverified. |
| Buttons do nothing | Open the downloaded HTML directly in a browser. Some embedded previews disable scripts and downloads. |
| A slide helper cannot import a module | Restore the entire skill directory from a single release. Keep `assets/locales/` and all sibling scripts together. |

## Update or remove

- **ChatGPT.** Imported copies do not receive automatic updates. Review a new version and use the plugin management options available to your account. If you must import a fresh copy, check which copy is active. Use the host’s removal controls to uninstall.
- **Codex.** Keep your application materials outside the skill directory. Move the old skill folder to a private backup location outside all discovery paths, then install the new folder and repeat the check. To roll back, restore the saved version. To uninstall, move only the installed `scholarhelm` folder out of the discovery path.
- **Offline.** Replace the worksheet with the new download. Separately saved HTML reports remain unchanged.
