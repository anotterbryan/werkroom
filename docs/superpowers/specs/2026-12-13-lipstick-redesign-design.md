# Lipstick mirror redesign — design (approved by Bryan 2026-12-13)

**Why:** the site holds a lot of great data but is clunky to navigate. Most visitors
arrive with a quick question ("who won season X?"), so the home page leads with a
greeting and a question bar, and the menu is simplified without removing anything.

**Approved design**
- Home: the lipstick mirror ("Hey hunty! / Welcome to the Werkroom, your #1 stop for
  everything Drag Race! / Ask me anything you want to know, I'm here to spill the T!"),
  kiss print + drawn heart; question bar (answers via the existing in-browser
  Librarian); quick-question chips; "Freshly crowned" winners.
- Look: white/blush surfaces, lipstick red (#b3122e) accents, soft cursive (Dancing
  Script) for titles. Applies to every existing view; nothing removed.
- Menu: six tabs — Home, Seasons, Queens, Explore, League, Shop (+ About). Phones: bottom
  bar with More (League, Shop, About). All old #routes keep working.
- Explore: 13 featured views (Lip-Sync Assassins, The Snatch Game, Placement Grid,
  Perfect Run Finder, Connection Finder, Nine Lives, Season Temperature, Lip-Sync Song
  Reuse, Winners' Circle, Trivia Night, Name-ology, Birthdays & Stars, Cross-Franchise
  Threads) + "See every data view" listing all groups.
- League and Shop: "We're werking on something fabulous — coming soon!" pages behind
  FEATURES flags (league:false, shop:false, ads:false).
- Showpieces (first two): Lip-Sync Assassins (lipstick-stroke bars draw in) and Nine
  Lives (hearts pop in; hovered heart and those before it full, later ones hollow).
  Remaining 11 showpieces follow later.
- Misua tribute: angel halo on her episode-2 square (Placement Grid / season detail);
  Miss Congeniality honor shown in the finale column.
- Reduced motion respected. Current site kept as classic.html. Preview link before swap.

**Approaches considered:** reskin-all (fast, shallow); showpieces-for-13 + reskin rest
(chosen); rebuild-all-animated (slow, hurts table-heavy views).
