# BCEF Phase 3 reader

The [framework](biblical-creation-epistemic-framework.md) contains the updated R4 text. Its version field supplies the phase and version date for the page and references.

## Build from the repository root

Run the following command with Python 3.8 or later. The build uses the standard library.

```sh
python3 docs/build.py
```

The script generates [index.html](index.html) and copies the numbered sections into the [skill references](../skills/bcef/references/).

| Reference | Source |
| --- | --- |
| 01 | Introduction and §§1–5 |
| 02 | §§6–9 |
| 03 | §§10–19 |
| 04 | §§20–22 |
| 05 | §23 |
| 06 | Separately maintained fallacy catalog |

Edit the Markdown source first. Rebuild and commit the generated files together. Review [SKILL.md](../skills/bcef/SKILL.md) and reference 06 for changes to terminology, procedures, or decisions.

To preview a draft without updating the skill, specify both paths.

```sh
python3 docs/build.py docs/biblical-creation-epistemic-framework.md preview.html
```

Open the output in a browser. The reader embeds its layout and navigation. It loads KaTeX from jsDelivr to typeset equations. The Markdown download on the published page uses the source file beside `index.html`.

## GitHub Pages

The reader uses relative links within `docs/`. The directory includes `.nojekyll` and the existing custom domain in `CNAME`. See [GitHub Pages publishing sources](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).
