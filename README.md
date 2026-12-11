# Wissel Lab website

Source for <https://swissel.github.io> (Jekyll + the Minimal Mistakes theme, served by
GitHub Pages). Every section of the site is driven by a small data file, so routine
updates never require touching HTML. You can edit everything directly on github.com:
open the file, click the pencil icon, edit, and "Commit changes". The site rebuilds
itself within a minute or two.

## Where things live

| To change…                    | Edit this file                                  |
|-------------------------------|-------------------------------------------------|
| Group members, photos, alumni | `_data/people.yml`                              |
| Experiments on the home page  | `_data/experiments.yml`                         |
| News                          | add a file to `_posts/` (see below)             |
| Publications                  | nothing: updated automatically (see below)      |
| Bio / career                  | `_pages/about.md`                               |
| Top menu                      | `_data/navigation.yml`                          |
| CV                            | replace `assets/images/swissel_CV.pdf`          |
| Home page intro text          | `index.html`                                    |

## People and photos

1. Upload a photo to `assets/images/people/` (on GitHub: "Add file" → "Upload files").
   A square crop of about 400×400 px works best; name it e.g. `ryan-krebs.jpg`.
2. In `_data/people.yml`, set that person's `photo:` to
   `assets/images/people/ryan-krebs.jpg`.

Anyone without a photo shows their initials. To add a group photo at the top of the
People page, fill in `group_photo:` at the top of `_data/people.yml`.

When someone leaves, move their entry from `current:` to `alumni:` and add `next:`
(where they went).

## News posts

Create a file in `_posts/` named `YYYY-MM-DD-short-title.md`:

```markdown
---
title: "New paper: something exciting"
tags: [paper, RNO-G]
---
A new paper led by ... is out in *Journal*.

**Paper:** A. Author *et al.*, [Journal 1, 2 (2027)](https://doi.org/...)
· [arXiv:2701.00000](https://arxiv.org/abs/2701.00000)
```

The four most recent posts appear on the home page; all of them are on `/news/`.
To add an image, upload it to `assets/images/` and write
`![description](/assets/images/file.jpg)`.

## Publications (automatic)

`_data/publications.yml` is regenerated from INSPIRE-HEP every Monday by a GitHub
Action (`.github/workflows/update-publications.yml`). It lists refereed journal articles
(proceedings are left out) plus arXiv preprints from the last 18 months. To update right
away, go to the **Actions** tab → **Update publications** → **Run workflow**.

A paper is highlighted as **group-led** when its first author is anyone in
`_data/people.yml` (matched on last name and first initial of `inspire_name`).

To adjust the list, edit `_data/publications_manual.yml`:

- `group_led:` arXiv numbers to highlight even if the first author isn't in the group
  (e.g. alphabetical collaboration papers).
- `exclude:` arXiv numbers or DOIs to hide.
- `overrides:` journal details INSPIRE is missing.
- `extra:` journal papers on ORCID that aren't claimed on INSPIRE. These are ignored
  automatically once the paper is claimed on INSPIRE.

Don't edit `_data/publications.yml` by hand; your changes will be overwritten.

## Previewing locally (optional)

```bash
bundle install
bundle exec jekyll serve      # then open http://localhost:4000
```
