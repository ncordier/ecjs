# ECJS — Les spécificités du vote agricole (2002)

A small static website: a French high-school civics exposé ("Exposé d'ECJS de
Première S, année 2003") about the agricultural vote in the 2002 French
presidential elections. All content is in French.

## Structure

```
index.htm … 7.htm             current site (HTML5, semantic markup)
style.css                     shared stylesheet
images/                       the only image folder — shared by both versions
                              (0.jpg, 1.jpg, 2.jpg, barre.gif)
archive/                      the original 2004 site, kept for reference
                              (its pages load images from ../images/)
tests/validate_site.py        standard-library checks for the current pages
.github/workflows/            CI running the same validation
```

Pages: `index.htm` (home) plus seven sections — `1.htm` Introduction,
`2.htm` Les chiffres, `3.htm` Un vote conservateur, `4.htm` Pourquoi ?,
`5.htm` Bibliographie, `6.htm` Histogramme, `7.htm` Glossaire.

## Switching between versions

- The footer of every page on the current site links to
  **Version archivée (site original)** → `archive/index.htm`.
- The archive's own "Quitter le site" link (`../index.htm`) leads back to the
  current site.

## Validation

Run the same check locally that GitHub Actions runs for pushes and pull requests:

```sh
python3 tests/validate_site.py
```

The validator uses only the Python standard library. It checks balanced markup,
local links and assets, image text alternatives, current-page navigation, and
accessible wrappers around data tables. Archived pages are excluded so the
original site remains verbatim.

## Technical notes

- All HTML/CSS files are **UTF-8** and declare `<meta charset="utf-8">`.
- The site has no build step, no JavaScript, and no external dependencies — plain static files.
- Serve the folder with any static file server, e.g.:

  ```sh
  npx http-server .        # then open http://localhost:8080/
  ```

- The archive pages still reference the long-dead Xiti/ovnet tracking scripts;
  they are kept verbatim for historical fidelity and simply do not load.
