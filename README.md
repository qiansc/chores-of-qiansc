# Chores of qiansc

Standalone HTML pages published with GitHub Pages.

- Site: https://qiansc.github.io/chores-of-qiansc/
- Page URL pattern: `https://qiansc.github.io/chores-of-qiansc/html/<slug>/`

## Layout

```
html/<slug>/index.html   one page per directory; images, CSS and JS may sit beside it
scripts/build_site.py    builds _site/ and the page index
.github/workflows/       deploys to GitHub Pages on every push to main
```

## Publish pages

1. Add one directory per page under `html/`. Use a short lowercase slug such as `game-art-references`.
2. Give each page a `<title>` and a `<meta name="description" content="...">`; the index uses both.
3. Commit and push to `main`. Several pages can go out in one push.

Preview locally:

```sh
python3 scripts/build_site.py
python3 -m http.server 8000 --directory _site
```

Everything in this repository is public.
