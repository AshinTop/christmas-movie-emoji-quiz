# Changelog

## 2.0.0 — Holiday Cinema redesign (2026-12-01)

- Fit the game to the actual iframe/visual viewport, including short mobile containers; replace page-length content with dialogs and adaptive controls.
- Retain the original 105-question bank, bilingual answers, five-minute timed challenge and local high-score key. No registration required; nickname optional.
- Add progressive, unranked ten-question multiple-choice practice; display streak, accuracy, result review and early-finish state.
- Credit each answer immediately, guard repeat input, use an absolute deadline, preserve draft text when canceling exit or changing language, and show both movie titles after answers and skips.
- Keep PNG scorecards, leaderboard export and sharing; remove runtime CDN styling and unused AI/frontend dependencies. Retain GA measurement ID and existing level/share/download event names.
- Make the static build reproducible with Node, output still `dist/`; add browser regression script.
