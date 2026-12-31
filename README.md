# Kames (कामेस) — Classic & Nepali Games

A minimalist, offline-first collection of **9 classic, Nepali and Bhutanese heritage games**, built as a single-file Progressive Web App (PWA) with native wrappers for **Android (APK)** and **Windows (.EXE)**.

Live site: https://kartproduction.github.io/kames/

---

## Included Games (9)

Rules for all nine games are below.

1. **Carrom Board (क्यारम बोर्ड)** — *New!* Classic tabletop flicking game. Play **Vs Bot**, **2 Players** or **4 Players (teams)**. Pull back and release the striker, pocket your own colour, cover the **Queen (रानी)**, and avoid fouls. 
2. **Baghchal (बाघचाल)** — Nepal's asymmetric strategy board game (4 tigers vs 20 goats).
3. **Guccha (गुच्चा)** — Classic street marble flicking game for 1–4 players or vs Bot. Choose **5, 10 or 15 marbles** in the ring before you start.
4. **Chungi (चुङ्गी)** — Keepy-uppy footbag arcade game for 1–4 players or vs Bot.
5. **Keshey (སྐེད་བཤེད།)** — Traditional Bhutanese belt wrestling (also played by Nepali-speaking Bhutanese communities).
6. **Khuru (ཁུ་རུ་)** — *New!* Bhutan's traditional dart sport. Throw heavy wooden darts across the field at the far target, with the wind against you. Play the Bot, or teams up to 4 v 4. 
7. **Chess (बुद्धिचाल)** — 8×8 chess with check detection, castling, en passant, pawn promotion, stalemate and a computer opponent.
8. **Ludo (लुडो)** — Classic 15×15 cross board for 2 to 4 players, with or without the computer.
9. **Tic-Tac-Toe (टिक-ट्याक-टो)** — Fast 3-in-a-row rounds for 1–2 players.

---

## Carrom Board Rules (as implemented)

- **Your colour only.** White and black coins; the red Queen is shared. 4 players play as teams (P1 + P3 white, P2 + P4 black), seated bottom, right, top and left.
- **Keep shooting** while you pocket one of your own coins. Otherwise the turn passes.
- **2 players on one phone:** the board turns itself around when it is Black's turn, so each player always shoots from the bottom. There is an "Auto-rotate board" switch under the board to turn this off (for example if you sit facing each other). 4-player games keep the board still.
- **Points:** only the board winner scores: 1 point for each of the opponent's coins left on the board, plus 3 if the winner covered the Queen, up to 12 per board.
- **Queen:** if you pocket it before any coin of your own, it simply returns to the centre. It can only be pocketed after you have already pocketed one of your own coins, and you must **cover** it by pocketing another of your coins on the next shot (or in the same shot). If you fail, the Queen goes back to the centre and your turn ends.
- **Fouls** (striker pocketed, an opponent's coin pocketed, the striker hitting a coin lying behind your own baseline, or pocketing any coin that was behind your line when you shot, or striking or pocketing a coin lying on one of the two diagonal lines on your own side): your turn ends, coins pocketed in that shot return to the centre, and one earlier coin of yours also returns. If you have none yet, you owe one (a "due") and the next coin you pocket goes back instead, as if it had not been pocketed.
- **Last coin:** pocketing your last coin before the Queen is covered is a foul.
- **Board ends** when a side clears all its coins after the Queen has been covered.
- **Toss:** chance decides who starts the first board, then the start passes on each new board.
- **Match:** the first side to 25 points wins.

---

## Baghchal (बाघचाल) Rules

- **Setup:** 4 tigers against 20 goats. Play vs Bot or 2 players.
- **Placing:** all goats are placed before any goat moves. Pieces move along the lines.
- **Capture:** a tiger jumps over a goat to an empty point in a straight line.
- **Win:** tigers with 5 captures; goats by trapping every tiger.

---

## Guccha (गुच्चा) Rules (as implemented)

- **Marbles:** pick 5, 10 or 15 marbles to start (your choice is remembered).
- **Flick:** press on your striker, pull back and let go. A marble counts once it is fully outside the ring.
- **Bonus shot:** knock a marble out and you shoot again. Otherwise the turn passes.
- **Win:** whoever has knocked out the most marbles when the ring is empty. Equal scores are a draw.
- **Bot:** Easy, Normal or Hard (shared with the other games).

---

## Chungi (चुङ्गी) Rules

- **Kick:** tap Left Foot or Right Foot (A / D or arrow keys) as the chungi comes down.
- **Combo:** alternating feet and kicking in the gold height band score extra.
- **Rounds mode:** 3 rounds, 1–4 players, optional computer (Easy, Normal, Hard).
- **Endless mode:** play solo for your best score.

---

## Keshey (སྐེད་བཤེད།) Rules

- **Hold:** waist belt only, with no striking or kicking.
- **Controls:** Player 1 uses A (pull), D (push), S (brace), W (throw). Player 2 uses the arrow keys. Phones use the on-screen buttons.
- **Throw:** push past the white marker until Throw glows.
- **Win:** best of 3 rounds. A round is won by throwing the opponent to the ground.

---

## Khuru (ཁུ་རུ་) Rules

- **Distance:** 20 m (traditional), 27 m (women, BIGSA) or 35 m (men, BIGSA).
- **Throw:** drag on the field, or set power and angle with the sliders. Watch the wind.
- **Turns:** every player on a team throws once, then the other team throws.
- **Points:** only the board winner scores: 1 point for each of the opponent's coins left on the board, plus 3 if the winner covered the Queen, up to 12 per board.
- **Win:** first team to 15, 25 or 33 points.
- **Modes:** solo vs AI, or 2-team pass and play from 1 v 1 to 4 v 4.

---

## Chess (बुद्धिचाल) Rules

- **Start:** White moves first. Tap a piece to see its legal moves.
- **Check:** you may not leave your king in check.
- **Special moves:** castling, en passant and pawn promotion.
- **End:** checkmate wins; stalemate is a draw.

---

## Ludo (लुडो) Rules

- **Start:** roll a 6 to bring a token out.
- **Extra roll:** after a 6, a capture or reaching home.
- **Capture:** landing on an opponent sends it back, except on safe squares.
- **Win:** first to bring all 4 tokens home, using exact rolls.

---

## Tic-Tac-Toe (टिक-ट्याक-टो) Rules

- Players take turns placing a mark.
- Three in a row, column or diagonal wins.
- A full board with no line is a draw.

---

## Key Features

- **Cross-platform:** Web (PWA), Android (APK) and Windows (.EXE).
- **Bilingual (EN • ने):** instant toggle between English and Nepali.
- **Match Log:** a **Log** tab records every game with Win / Loss / Draw, mode and time (saved on your device with `localStorage`).
- **Filters** on the home page, plus an in-game Rules pop-up for every game and sound toggle.
- **Interactive demos:** live Mobile and Windows preview frames on the homepage.
- **Offline ready:** the app works without internet (after the first visit on the web), with synthesized sound effects.

---

## Build & Run

### Web / local preview
Open `index.html` in a modern browser, or serve the folder:
```bash
npx serve .
```

### Android (APK) and Windows (.EXE)
Both apps wrap `index.html`, so a new game such as Carrom Board is included automatically. Builds run on GitHub Actions (`.github/workflows/build.yml`) every time you push to `main`:

- **Web:** published to GitHub Pages.
- **Android:** `Kames.apk` (and `Kames.aab` for Google Play), added to the `latest` release.
- **Windows:** `Kames-Windows.exe`, added to the same release.

To build the Windows app on your own PC:
```bash
mkdir -p desktop/www
cp index.html manifest.webmanifest icon.svg icon-192.png icon-512.png desktop/www/
cp icon-512.png desktop/icon.png
cd desktop
npm install
npx electron-builder --win portable --publish never
```

---

## License

© 2026 Kart Production. All rights reserved.
