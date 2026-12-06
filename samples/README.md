# Portfolio Samples

Four short, fully designed pieces, written and designed by MD Writers for MD
Writers. Nobody commissioned them and no client's privacy pays for them, so
they can be shown at full resolution and handed out as PDFs.

| Piece | Pages | Shows |
|---|---|---|
| Business Book Chapter | 10 | Pull quote, framework diagram, case box, chapter summary |
| Cookbook Spread | 12 | Headnotes, ingredient columns, step numbering, technique page |
| Travel Guide Chapter | 16 | Drawn map, at-a-glance box, day itinerary, plates |
| Memoir Opening | 8 | Drop cap, section-break ornament, paced first chapter |

## Build

```bash
python samples/build.py business
```

Same pipeline as the KDP books: markdown-ish source to paged-media HTML, Edge
headless to PDF, then PyMuPDF for the bleed fill, folios and outline. Output
lands in `public/samples/` so the portfolio page can link it directly.

## Imagery

Everything here is drawn in SVG rather than photographed. That is deliberate:
these pieces are owned outright with no licence attached to anything in them,
which is the whole point of building samples instead of showing client work.
