# Changelog

## 2.1.0 — Expanded holiday movie collection (2026-12-01)

- Expand the question bank from 105 to 200 unique titles (44 easy, 99 medium, 57 hard), adding 95 bilingual movie and holiday-special clues.
- Remove ambiguous cross-film aliases (Olaf, Jack Frost for Santa Clause 3, Ryan Reynolds, Angela’s Christmas Wish for the first film). Canonical titles remain accepted.
- Show the live question count in the rules dialog and validate duplicate clues, bilingual titles and cross-question aliases at build time.
- Preserve the two game modes, existing high scores and adaptive game layout.

## 2.0.0 — Holiday Cinema redesign (2026-12-01)

- Fit the game to the actual iframe/visual viewport, including short mobile containers; replace page-length content with dialogs and adaptive controls.
- Retain the original 105-question bank, bilingual answers, five-minute timed challenge and local high-score key. No registration required; nickname optional.
- Add progressive, unranked ten-question multiple-choice practice; display streak, accuracy, result review and early-finish state.
- Credit each answer immediately, guard repeat input, use an absolute deadline, preserve draft text when canceling exit or changing language, and show both movie titles after answers and skips.
- Keep PNG scorecards, leaderboard export and sharing; remove runtime CDN styling and unused AI/frontend dependencies. Retain GA measurement ID and existing level/share/download event names.
- Make the static build reproducible with Node, output still `dist/`; add browser regression script.
