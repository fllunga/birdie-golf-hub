# Content tools (used by the twice-weekly guide routine)

1. Competitors: for the keyword, take the top 4 matching Google results. In Chrome, open each page and run `g2.js` with the javascript tool; it returns the page's title/H1/headings/word count plus phrase counts in ~950-char chunks. Join the chunks and save with
   `python3 tools/save.py <slug> 01 < chunk.txt` (writes briefs/<slug>/01.json).
2. Targets: `python3 tools/build_grams.py "<keyword>" briefs/<slug> briefs/<slug>/targets.json`
3. Write the page as a `page(...)` block in a file (same shape as content_howto.py), then score:
   `python3 tools/score.py <draft.py> briefs/<slug>/targets.json x` — must print PASS.
4. Add the page to content_howto.py (or content_rules.py for rules/terms pages), add its photo to photos.py, add a pattern for it to linking.TERMS, and add link sentences from existing pages with `python3 tools/insert_links.py <links.json>` until `python3 build.py` shows "internal link audit: clean".
