# ECJS — Les spécificités du vote agricole (2002)

A small static website: a French high-school civics exposé ("Exposé d'ECJS de
Première S, année 2003") about the agricultural vote in the 2002 French
presidential elections. All content is in French.

## Structure

```
index.htm … 7.htm   current site (HTML5, semantic markup)
style.css           shared stylesheet
images/             the only image folder — shared by both versions
                    (0.jpg, 1.jpg, 2.jpg, barre.gif)
archive/            the original 2004 site, kept for reference
                    (its pages load images from ../images/)
```

Pages: `index.htm` (home) plus seven sections — `1.htm` Introduction,
`2.htm` Les chiffres, `3.htm` Un vote conservateur, `4.htm` Pourquoi ?,
`5.htm` Bibliographie, `6.htm` Histogramme, `7.htm` Glossaire.

## Switching between versions

- The footer of every page on the current site links to
  **Version archivée (site original)** → `archive/index.htm`.
- The archive's own "Quitter le site" link (`../index.htm`) leads back to the
  current site.

## Technical notes

- All HTML/CSS files are **UTF-8** and declare `<meta charset="utf-8">`.
- No build step, no JavaScript, no external dependencies — plain static files.
- Serve the folder with any static file server, e.g.:

  ```sh
  npx http-server .        # then open http://localhost:8080/
  ```

- The archive pages still reference the long-dead Xiti/ovnet tracking scripts;
  they are kept verbatim for historical fidelity and simply do not load.
