# Lipstick Redesign Implementation Plan

> Executed natively in-session (Bryan approved the design and asked for a preview link).

**Goal:** ship the approved lipstick-mirror look as `site/preview.html`, then swap it in.
**Architecture:** `scripts/make_lipstick.py` transforms `site/index.html` (palette swap,
theme CSS, new header/tab bar, new views) into `site/preview.html`, so data rebuilds and
future index edits never conflict. On approval: index.html -> classic.html, preview -> index.html.
**Tech:** vanilla HTML/CSS/JS single file (existing pattern), Chart.js, Playwright smoke test.
**Spec:** docs/superpowers/specs/2026-12-13-lipstick-redesign-design.md

## Global constraints
- Never edit site_data.js by hand; never `loading="lazy"`; keep fan disclaimer; keep ROUTE_ALIASES working.
- Reduced motion: all new animation off under `prefers-reduced-motion: reduce`.

## Review focus
1. Every one of the ~50 views renders with 0 page errors (Playwright loop over VIEWS).
2. Light theme contrast: no cream-on-white text left (screenshot spot-check of 12 views).
3. Phone width (390px): bottom tab bar + More menu reachable, nothing hidden behind it.
4. Old deep links (#season:AS11, #queen:Q0001, aliases) still open the right view.
5. Home question bar answers "who won season 5" via the Librarian.

## Tasks
1. Palette + theme CSS + fonts (transform rules; charts follow via CTXT/CGRID).
2. Header tabs (desktop) + bottom tab bar with More (phone); hide old sidebar; tab<-view group mapping.
3. Home view: mirror SVG, question bar -> ask view with pending question, chips, freshly crowned.
4. Explore, League, Shop views; FEATURES flags.
5. Showpieces: Lip-Sync Assassins bars; Nine Lives hearts with hover fill.
6. Misua halo (status-less episode after a death moment) in placement grid / season detail.
7. Smoke test all views desktop + phone; screenshots; push preview.html; send link.
