Visit **[swissel.github.io](https://swissel.github.io)** 🚀

# Wissel Lab website

Source for <https://swissel.github.io>, built with the
[Lab Website Template](https://greene-lab.gitbook.io/lab-website-template-docs)
(LWT). You can do everything below on github.com: open a file, click the pencil
icon, edit, and commit. GitHub Actions rebuilds the site automatically.

**Tip:** make edits on a new branch and open a pull request. A bot comments on the
PR with a link to a live preview of your changes before they go live.

## Where things live

| To change…                     | Edit this                                             |
|--------------------------------|-------------------------------------------------------|
| Home page text                 | `index.md`                                            |
| Experiments                    | `_data/experiments.yaml`                              |
| Team members                   | one file per person in `_members/`                    |
| Member photos                  | `assets/images/people/<file name>.jpg`                |
| Alumni                         | `_data/alumni.yaml`                                   |
| News                           | add a file to `_posts/`                               |
| Publications                   | automatic (see below); tweaks in `_data/sources.yaml` |
| Bio / career                   | `_members/stephanie-wissel.md`                        |
| CV                             | replace `assets/images/swissel_CV.pdf`                |
| Colors                         | `_styles/-theme.scss` (`--primary`)                   |
| Header photo, title, links     | `_config.yaml`                                        |

## Team members and photos

Each person has a file in `_members/`, e.g. `_members/ryan-krebs.md`:

```yaml
---
name: Ryan Krebs
image: assets/images/people/ryan-krebs.jpg
role: postdoc            # principal-investigator, research-faculty, postdoc, phd, undergrad
description: Postdoctoral Researcher   # optional; overrides the default role title
aliases:
  - R. Krebs
---
A short bio goes here.
```

**Photos:** upload a square photo (about 500×500 px) to `assets/images/people/`
with the file name already listed in that person's `image:` line (e.g.
`ryan-krebs.jpg`). Until then, a placeholder silhouette is shown.

**Group photo:** upload it to `assets/images/people/group.jpg` and un-comment the
figure line near the top of `team/index.md`.

**When someone leaves:** delete their `_members/` file and add them to
`_data/alumni.yaml` (with `next:` for where they went, and `inspire:` so their
first-author papers stay highlighted).

## News posts

Add a file to `_posts/` named `YYYY-MM-DD-short-title.md`:

```markdown
---
title: "New paper: something exciting"
author: stephanie-wissel
image: assets/images/gno_tent.jpg   # optional thumbnail
tags: [paper, RNO-G]
---
A new paper led by ... is out in *Journal*.

**Paper:** A. Author *et al.*, [Journal 1, 2 (2027)](https://doi.org/...)
```

## Publications (automatic)

Papers are pulled from INSPIRE-HEP by `_cite/plugins/inspire.py` (settings in
`_data/inspire.yaml`): refereed journal articles plus arXiv preprints from the last
18 months. Conference proceedings are left out. The list is refreshed on every push,
and every Monday a bot opens a pull request if anything new appeared. Merge it to
publish.

Papers whose first author is a current member (`_members/`) or alum
(`_data/alumni.yaml`) are tagged **group-led** and shown at the top of the
Publications page.

Use `_data/sources.yaml` to:
- tag a paper group-led when the first author isn't in the group (alphabetical
  collaboration lists),
- hide a paper (`remove: true`),
- add a journal paper that isn't claimed on your INSPIRE profile.

Don't edit `_data/citations.yaml`; it is regenerated automatically.

## One-time setup (already done if the site is live)

1. **Settings → Pages:** Source = "Deploy from a branch", Branch = `gh-pages`, `/ (root)`.
2. **Settings → Actions → General → Workflow permissions:** "Read and write
   permissions", and tick "Allow GitHub Actions to create and approve pull requests".
