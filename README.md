# Biblical Creation Epistemic Framework (BCEF)

The Biblical Creation Epistemic Framework (BCEF) is a method for evaluating scientific, statistical, empirical, and historical claims from the premise that Scripture is authoritative and true, the biblical creation account is actual history, and the present creation is about 6,000 years old.

Phase 3 evaluates each claim independently. Preserve reliable evidence even when a proposed explanation conflicts with BCEF. A study may yield no reliable findings.

BCEF separates direct observation from calibration, physical interpretation, and out-of-domain extrapolation. It compares models by scriptural alignment, empirical fit, operational rigor, explanatory coverage, and assumption cost.

## Repository layout

- `docs/biblical-creation-epistemic-framework.md`: Phase 3 Markdown specification based on updated R4 (23 sections, single source of truth).
- `docs/index.html`: Standalone HTML documentation generated from the Markdown source.
- `docs/build.py`: Python 3.8+ standard-library script that rebuilds the page and references 01–05.
- `skills/bcef/SKILL.md`: Base agent skill file for AI assistants.
- `skills/bcef/references/`: Six modular reference files (`bcef_reference_01_foundations.md` through `bcef_reference_06_logical_fallacies.md`) for on-demand loading.

## Install the BCEF agent skill

Before uploading to Gemini or ChatGPT, prepare a `.zip` archive of `skills/bcef/` so `SKILL.md` sits at the archive root alongside the `references/` folder:

```bash
cd skills/bcef
zip -r ../../bcef-skill.zip SKILL.md references/
```

### Gemini app (web and mobile)

Gemini supports native `SKILL.md` folder and `.zip` uploads.

1. Open [gemini.google.com](https://gemini.google.com) on a desktop browser using your personal Google Account.
2. Open **Menu > Customize > Skills**.
3. Select **Create > Upload** and choose the `skills/bcef/` folder or `bcef-skill.zip`.
4. Review the parsed skill details and select **Create**.
5. Invoke the skill in any web or mobile chat with `@bcef`.

### ChatGPT app (web, desktop, and mobile)

ChatGPT supports native Skills uploads on eligible plans.

1. Open [chatgpt.com](https://chatgpt.com) or the ChatGPT desktop app.
2. In the sidebar, open **Plugins > Skills** (or **Skills** in the desktop app).
3. Select **Add > Upload from your computer** and upload `bcef-skill.zip`.
4. Invoke the skill in chat with `@bcef`.

**Fallback for plans without the Skills tab:** Create a **Project** or **Custom GPT**, paste the contents of `skills/bcef/SKILL.md` into its instructions, and upload the six files from `skills/bcef/references/` as knowledge files.

### Grok app (web and mobile)

The consumer Grok chat app does not have a native `SKILL.md` uploader. Use **Grok Projects** instead:

1. Open [grok.com/project](https://grok.com/project) and create a new Project named `BCEF`.
2. Upload `skills/bcef/SKILL.md` and all six files from `skills/bcef/references/` as Project files.
3. Add this line to Project Instructions: `Follow the evaluation workflow, certainty classes, and rules in SKILL.md, loading the matching reference file from references/ when needed.`
4. Start chats inside the `BCEF` Project to run evaluations.

**Grok Build (coding agent):** Copy `skills/bcef/` into `.grok/skills/bcef/` for a single repo or `~/.grok/skills/bcef/` for global use.

### CLI coding agents

Tools that follow the `agentskills.io` layout (such as Codex, Claude Code, OpenCode, and Gemini CLI) can use `skills/bcef/` directly. Copy `skills/bcef/` into `.agents/skills/bcef/` (or your agent's local skills directory), or install from GitHub if your CLI supports `npx skills add`.

## Rebuild the HTML page and skill references

Edit `docs/biblical-creation-epistemic-framework.md`, then run:

```bash
python3 docs/build.py
```

The default build writes `docs/index.html` and reference files 01–05. Review `skills/bcef/SKILL.md` and the fallacy catalog (06) separately when the rules change. See [the build notes](docs/README.md).
