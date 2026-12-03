# Lyubomir Angelov’s engineering portfolio

A static project portfolio and blog. The published site is in `docs/`. Every page has its own URL. The site uses relative links and has no runtime dependencies.

## Publish to GitHub Pages

Extract this archive into the root of your GitHub repository and commit the files. In the repository’s Settings → Pages, choose Deploy from a branch, select the branch containing these files, select the /docs folder, and save. For a personal site, use a repository named after your GitHub account followed by .github.io. A project repository works as well.

## Edit projects and notes

Edit a file in `content/projects/` or `content/notes/`. To add an entry, copy a file in the corresponding directory and rename it. The filename becomes the URL slug. Keep its header fields, then add paragraphs and second-level headings. The generator supports plain-text paragraphs, headings beginning with two hash marks, `- ` bullet lists, `|`-delimited tables and inline `[text](url)` links. Put each paragraph on a single line. Every project needs a `Track:` header (`Enterprise` or `Scientific`); the project index groups by track, then by `Category:`.

A line `::figure <key>` inserts a benchmark bar chart defined in `FIGURES` in `build.py`. Files in `static/` are copied verbatim into the output, for example `static/reports/silicon-photonics-acceptance.html`, the acceptance report from the automated-chip-design-platform repository.

Rebuild from the repository root with Python 3.9 or newer:

```sh
python build.py --output docs
```

Commit both your edited sources and the generated pages. To adjust contact links, navigation, related articles or the home page, edit `build.py`. Layout and typography live in `style.css`.

## Local preview

```sh
python -m http.server 8000 --directory docs
```

Open http://localhost:8000 in a browser.
