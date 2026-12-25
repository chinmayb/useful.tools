# Chess improvement from your own games

Find out *why* you lose, using your chess.com games and Stockfish. No guessing, no generic advice.

## Files
| File | Purpose |
|---|---|
| `chesscom_rapid_pgn.py` | Download all your games of one time class from chess.com (stdlib only) |
| `stats.py` | Quick stats from the PGN (no engine): results by year, colour, opening, clock use |
| `analyze.py` | Runs Stockfish over your last N games, records the centipawn loss of each of your moves |
| `report.py` | Summarises `analyze.py` output: blunders by phase, worst moves, openings with early mistakes |
| `blunder_types.py` | Classifies each big blunder by the opponent's best reply (hung piece, greedy capture, quiet fork/pin...) and compares time spent on blunders vs normal moves |

## Setup
```bash
brew install stockfish            # or apt install stockfish
python3 -m venv .venv && .venv/bin/pip install chess
```

## Run
```bash
python3 chesscom_rapid_pgn.py YOUR_USERNAME            # -> yourusername_rapid.pgn
python3 -I stats.py yourusername_rapid.pgn YOUR_USERNAME
.venv/bin/python -I analyze.py yourusername_rapid.pgn out.json YOUR_USERNAME 150   # ~15 min for 150 games
.venv/bin/python -I report.py out.json
.venv/bin/python -I blunder_types.py yourusername_rapid.pgn out.json
```
`analyze.py` only keeps games whose `TimeControl` header is `600` (10 min). Pass a fifth argument to change it, e.g. `180` for 3-min blitz (`stats.py` takes it as its third argument).

## How to read the report
- **avg CPL by phase**: average centipawn loss per move (capped at 500). Compare phases: where is it highest?
- **Blunder** = a move losing at least 300 cp. **Mistake** = 150-300 cp. Moves played in positions already worse than -6 or better than +8 are ignored, so lost positions don't inflate the counts.
- **Phase of FIRST blunder in lost games**: tells you whether to study openings, middlegame tactics or endgames.
- **Games not won despite >= +3.0**: how often you fail to convert.
- **Worst 10**: open each game link and see what you missed.

## Example finding (anonymised: one ~1550 rapid player, last 150 games)
- Hypothesis from header stats: "my openings are bad, especially as Black." Engine analysis showed that was mostly wrong: opening CPL 35 vs 72 (middlegame) and 77 (endgame).
- 52 of 78 lost games had their first blunder in moves 11-25.
- About half of the non-wins were games with at least a +3.0 advantage at some point: conversion matters more than opening theory.
- Blunder types: ~45% the opponent answered with a quiet move (fork/pin/threat) that was not seen, ~25% hung pieces or pawns, ~11% greedy captures, ~11% missed checks/forks, ~5% allowed mate (Stockfish is multi-threaded, so exact counts vary by a few % between runs).
- Blunders took longer than normal moves (median 10.5s vs 5.8s): the player was thinking about their own plan, not the opponent's.

## Coaching plan that follows from findings like these
1. **One habit, from move 11 on: the Opponent Question.** Before each move ask "what would my opponent love to do after this?" Check their checks, then captures, then my undefended pieces. About 5 extra seconds per move.
2. **Drill 1 (15 min/day):** puzzles with themes Fork, Pin, Skewer, Discovered attack, Hanging piece. Aim for accuracy, not speed.
3. **Drill 2 (weekly):** replay your worst-10 games, stop at the blunder, find the opponent's winning reply yourself, then write one line: "I missed that their ___ could ___."
4. **Drill 3:** convert won positions (up a piece/rook) against a friend or computer. Trade pieces, allow no counterplay.
5. Re-run the analysis after ~30 new games and compare blunder types and counts, not just rating.

## Caveats
- Depth 12 is fast but shallow, so some labels will be off. Raise `depth=` in `analyze.py` for more accuracy (slower).
- Thresholds (300 / 150 cp, -600 / +800 cutoffs) are arbitrary choices; adjust in `report.py`.
- Time pressure per blunder is not analysed (the PGN has `[%clk]` data if you want to add it).
- Results are about one player's sample. Don't over-read small counts (e.g. one opening with 3 games).
- The downloader uses chess.com's public API; be polite (it sleeps between requests).
