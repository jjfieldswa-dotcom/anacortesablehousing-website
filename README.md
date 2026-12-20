# Anacortes Able Housing Initiative: website

Static site (plain HTML/CSS/JS, no framework). Deployed by Cloudflare from `main`.

- Build command: none
- Output directory: `/` (repo root)

## Layout
- `index.html`, `our-mission/`, `progress/`, `about/`, `donate/`, `contact-us/`, `404.html`: generated pages
- `assets/css/style.css`, `assets/js/site.js`: styles and scripts (edit directly)
- `tools/build.py`: regenerates every HTML page from shared templates (header, footer, press strip, donate button live in one place). Edit copy there, run `python3 tools/build.py`, commit.
- `_headers`, `_redirects`: Cloudflare security headers, and redirects from old WordPress URLs

## STAGING: remove before launch
`STAGING = True` in `tools/build.py` adds a `noindex` meta tag to every page and makes `robots.txt` block all crawlers. On launch day set it to `False`, run `python3 tools/build.py`, commit and push. The sitemap and canonical URLs already point at https://anacortesablehousing.org.

## Before the old WordPress.com site goes away
Images and the 3 videos still load from the old site. Run `python3 tools/fetch_assets.py` then `python3 tools/build.py --local` to switch to local images, and re-host the videos (VideoPress GUIDs in `tools/build.py`: X8OAWP5b, mPmI2jer, 2Dd8MlJF; originals at videos.files.wordpress.com/<GUID>/). Export the Subscribe list from WordPress.com.

## Notes
- Logo is used exactly as supplied and never modified.
- Single donate link everywhere: PayPal button `ZHXW657GUWTYY`.
