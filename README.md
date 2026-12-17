# Christmas Movie Emoji Quiz | 圣诞电影 Emoji 猜谜

**Embed URL:** [https://crazy3d.org/embed/christmas-movie-emoji/](https://crazy3d.org/embed/christmas-movie-emoji/). Use this URL as the iframe source.

**[Play on Crazy3D](https://crazy3d.org/christmas-movie-emoji)** · [中文介绍](#中文介绍) · [Direct game](https://crazy3d.org/embed/christmas-movie-emoji/) · [Christmas Pictionary](https://crazy3d.org/christmas-pictionary)

Decode emoji clues, guess a holiday movie and enjoy a festive cinema night. The game contains 200 movie and holiday-special clues, accepted aliases, English and Chinese interfaces, and two ways to play. No account or AI API key is needed.

## How to play

- **5-minute challenge:** type a movie title in English or Chinese. Correct answers earn one point; incorrect answers and skips earn zero. The shared 300-second clock continues during feedback. Each new round shuffles the complete question bank.
- **Relaxed practice:** answer ten multiple-choice questions (four easy, four medium, two hard), with no timer. Choose an answer, see the correct title, then tap Next. Practice scores are separate from the ranked challenge.
- Both modes show feedback, streaks, accuracy and an answer review. Finish early to see your results, or replay for a new round.

Matching normalizes Unicode compatibility characters, case, whitespace and punctuation, then compares against the official titles and accepted aliases. It is not arbitrary typo correction. Nicknames are optional. Local high scores retain each nickname's best timed-round score in the same browser; there is no online or cross-device leaderboard. Result and leaderboard cards can be saved as PNG images; sharing uses the browser's native share or clipboard when supported.

## Question bank (v2.1.0)

The 200 questions include 44 easy, 99 medium and 57 hard clues. The 95 additions cover holiday animation and specials, classic cinema, newer festive releases, family comedies and international holiday romances. English titles are used alongside Chinese display titles and aliases; Chinese names may vary by region, and less widely distributed titles may use descriptive translations. Ambiguous aliases shared by different films are excluded. Both modes use the same bank; existing local scores remain compatible. Film references consulted include [Netflix holiday titles](https://www.netflix.com/browse/genre/107093), [Netflix 2025 holiday guide](https://www.netflix.com/tudum/features/holiday-watch-guide) and [Christmas film list](https://en.wikipedia.org/wiki/List_of_Christmas_films).

## Window fit and accessibility

The game fills the available iframe viewport instead of adding a second full-height page. Wide windows place the clue beside the controls; narrow windows stack them. Height-specific layouts support the Crazy3D mobile frame (300–460 CSS pixels high), and the visual viewport is used when a software keyboard reduces available height. Extremely small or zoomed windows fall back to scrolling within the game rather than clipping controls. Practice can be played without a keyboard. Rules, leaderboard, and full answer review are scrollable dialogs, not extra game-page sections. Motion is reduced when the operating system requests it.

## Development

The v2 entry point is a dependency-free HTML/CSS/JavaScript application. Vite remains an optional local development/preview server. The production build copies the four self-contained application files to `dist/` using Node.js; external GA loading is optional for play. The previous React implementation remains in Git history.

```bash
npm install
npm run dev
npm run build
npm run preview
```

`npm run build` works without npm dependencies. Vite development listens on port 3000. Deploy `dist/` as before. Important files:

- `index.html`: application entry, metadata and existing GA tag.
- `quiz.css`: adaptive portrait, landscape and short-frame layouts.
- `quiz.js`: game state, timer, scoring, localization and UI.
- `services/questionBank.js`: the expanded 200-question bank, including aliases and difficulty.
- `scripts/build.mjs`: validated static production output.
- `test-browser.py`: browser regression across frame sizes and languages.

To run browser tests, install Python Playwright, install Chromium (or use a system Chromium), run `npm run build`, then `python test-browser.py`. On a restricted environment where browser URL navigation is blocked, `QUIZ_SRCDOC=1` runs the same built assets inline in a real iframe with a storage shim. That fallback does not test browser-origin storage, native sharing or download permissions.

## 中文介绍

**[在 Crazy3D 玩圣诞电影 Emoji 猜谜](https://crazy3d.org/christmas-movie-emoji)**

观察表情符号，猜出它代表的电影。现有 200 道电影及节日特辑题目，支持中英文答案和休闲练习模式，适合手机、家庭聚会和独立挑战。

- **5 分钟挑战**：输入中英文片名，答对得 1 分，答错或跳过不得分。整局 300 秒倒计时；反馈期间计时继续。
- **休闲练习**：每局 10 道选择题，难度由易到难，不限时，也不计入排行榜。
- 游戏中显示剩余时间或答题进度、得分及连对数；结束后可查看正确率、最高连对数、答题回顾和本地排行。
- 无需注册，昵称选填。排行榜仅保存在当前浏览器。成绩卡和榜单支持 PNG 下载，分享能力取决于浏览器。
- 宽屏采用左右布局，窄屏采用上下布局；针对 Crazy3D 手机游戏框的 300–460px 高度另有紧凑模式。规则、排行榜和回顾均通过独立弹窗查看。

游戏分享链接使用 Crazy3D 玩家页 `https://crazy3d.org/christmas-movie-emoji`，嵌入地址继续使用 `https://crazy3d.org/embed/christmas-movie-emoji/`。

## Credits and licensing

Made with ❤️ and 🎄 by [Crazy3D](https://crazy3d.org/). Film titles are used as quiz references. The previous README identified the project as MIT-licensed; a standalone LICENSE file is not present. Confirm the intended license with the maintainer before redistributing.
