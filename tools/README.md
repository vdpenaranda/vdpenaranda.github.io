# IMO page tools

The IMO pages (`imo/index.html`, `imo/sara-duterte-verdict/index.html`, `imo/desert-chant/index.html` and `imo/frieren-episode-one/index.html`) are generated. Edit the builder, not the HTML.

- `build_imo.py`: all post text, the senator table (`S`), roll-call order (`ORDER`), sources (`SOURCES`) and the simulator. Cite a source in the text with `c("part of its title")`; each phrase must match exactly one source title.
- `desert_chant/`: body (`body.html`) and figure script (`script.js`) for IMO-002, read by `build_imo.py`.
- `frieren/`: body (`body.html`) for IMO-003, read by `build_imo.py`.
- `build_sitemap.py`: runs at the end of `build_imo.py`. Adds every IMO entry to `sitemap.xml` and labels it `IMO-NNN · Short title` in `sitemap.xsl` (code from the page footer, title from `<title>` cut at the first colon). A page's `lastmod` moves to today only when its HTML changed since the last commit.
- `preview_imo.py`: makes self-contained preview copies to open in a browser before publishing.

```bash
python3 tools/build_imo.py
python3 tools/preview_imo.py v19
```

Styles live in `imo/imo.css` and are edited directly.
