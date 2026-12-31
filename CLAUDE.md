# DraigWorks website

Context for Claude Code, carried over from the "Draigworks" project in claude.ai.

## About DraigWorks
- DraigWorks is Jon Anderson's digital product studio: SaaS, apps, games, and web page building.
- Based in Wales, works with clients worldwide.
- New service line: AI workflows, AI agents and AI employees (answering phones, processing emails, etc.).
- Contact email: solutions@draigworks.uk (all website enquiries go here).

## Pricing (web page building service)
- Landing page: £450
- Business website: £950

## Hosting and deployment
- Live at https://draigworks.uk
- Domain on Cloudflare; site hosted on GitHub Pages.
- Static site: `index.html` (home), `work/index.html` (case studies), `images/`, `images/thumbs/`, `sitemap.xml`, `robots.txt`.

## Design direction
- Colour scheme (chosen December 2026, replaced the dark theme): nutmeg white page, nutmeg brown text, deep red accent. Key CSS variables, set in the "v5 nutmeg" `:root` block at the end of each page's `<style>` (it overrides the older dark `:root` blocks above it):
  `--bg #f3ece3`, `--bg-2 #ebdfd1`, `--tone #e8d8c5`, `--panel #faf6f1`, `--text #3a2216`, `--red #a81c30`, `--red-hover #8f1527`, `--spice #8a5532`.
- Solid colour only: no gradients, glows or fading red (Jon dislikes them). The logo "A" is one solid red on the pages.
- The home hero has solid layered hills (`.ridges`), front hill red; the "Have an idea?" banner is solid red. The dark version is in `_build/backup-2026-12-27/`.
- Fonts via `--font-display`, `--font-sans`, `--font-mono`.
- Aim: more modern and slick, within this palette.
- Electronic circuit styling has been dropped; don't reintroduce it.
- Current look is the "v3 editorial" CSS layer at the end of each page's `<style>`: left-aligned type, accent words (`.grad`) in Instrument Serif italic solid red (no gradient text), square corners, hairline grids, numbered mono section labels. The pre-v3 pages are in `_build/backup-2026-11-28/`.
- A "v4 refinement" layer follows v3 on both English pages: static valley ridges (`.ridges` SVG) along the bottom of the home hero (replaced the fake product console; the user rejected a large animated "A" peak), headline rise on load, no decorative button arrows, no cursor glow on cards, single-colour hairline icons, larger facts strip. Pre-v4 pages are in `_build/backup-2026-12-01/`.
- English/Welsh: the Welsh pages (`cy/index.html`, `cy/work/index.html`) are generated, not hand-edited. Edit the English page and the `CY` / `ATTR` / `META` dictionaries in its script, then run `python _build/build_cy.py` and fix any "no Welsh for" lines it prints. The EN/CY switch links between `/` and `/cy/`, with hreflang tags in each head and in `sitemap.xml`.

## Work / case studies page
- Case studies are presented as examples built for customers, on a separate page at `/work/`, labelled "Case studies" ("Astudiaethau achos") in the menu.
- Products shown:
  - **Draig Dental Compliance**: SaaS for HIW (Healthcare Inspectorate Wales) inspections for Welsh dentists, with full HR and group management. Served at https://draigworks.uk/dental-compliance/dw/
  - **Detective game**: murder mystery set in present-day Wales with AI witnesses and suspects.
  - **Valley Life**: bilingual town-building game set in the Welsh valleys from 1800 onwards.
  - **Smart home IoT app**: device control, status updates, routines, schedules, alerts.
  - **Ironworks** (Welsh: Gwaith Haearn): steampunk factory-building browser game.

## Writing style
- UK English spelling.
- No em dashes.
