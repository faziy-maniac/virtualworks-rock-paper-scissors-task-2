# Rock Paper Scissors

Play Rock Paper Scissors against a fair computer opponent in the terminal or browser. The first player to win 3 rounds wins the match. Draws are replayed and do not change the score.

## Play in a browser

Open [Rock Paper Scissors](https://faziy-maniac.github.io/virtualworks-rock-paper-scissors-task-2/) to play without installing anything. To preview the browser version locally, run `python -m http.server 8000` in this folder and visit `http://localhost:8000`.

## Run the terminal game

Requirements: Python 3.10 or newer. The game uses only the standard library.

```sh
python rps.py
```

On Windows, you can also run `py rps.py`.

Enter `rock`, `paper`, or `scissors`. The shortcuts `r`, `p`, and `s` also work. Invalid entries are retried without adding a round.

## Files

- `rps.py` contains the terminal game and win rules.
- `test_rps.py` contains the supplied test suite.
- `test_main.py` checks invalid input, draws, scoring, and rematch behavior.
- `rules_table.md` lists the nine possible matchups.
- `sample-game.txt` contains the full recorded match.
- `index.html`, `game.css`, and `game.js` make up the browser game.
- `test-game.cjs` checks the browser game's rules and move choices.

## Tests

```sh
python -m unittest -v
```

All ten Python tests pass. They cover all matchups, input, fair computer moves, draws, match endings, and rematches.

The browser game rules can also be tested with Node.js 18 or newer:

```sh
node --test test-game.cjs
```

## Sample match

```text
=== Rock Paper Scissors ===
Rock beats scissors. Paper beats rock. Scissors beat paper.
First to 3 round wins takes the match. Draws are played again.
Rock, paper, or scissors? x
Enter rock, paper, or scissors (r, p, or s).
Rock, paper, or scissors? rock
You played rock. Computer played scissors.
Round result: You win. Rock beats scissors.
Score: you 1 - 0 computer
Rock, paper, or scissors? paper
You played paper. Computer played rock.
Round result: You win. Paper beats rock.
Score: you 2 - 0 computer
Rock, paper, or scissors? scissors
You played scissors. Computer played scissors.
Round result: Draw.
Score: you 2 - 0 computer
Rock, paper, or scissors? rock
You played rock. Computer played paper.
Round result: Computer wins. Paper beats rock.
Score: you 2 - 1 computer
Rock, paper, or scissors? paper
You played paper. Computer played scissors.
Round result: Computer wins. Scissors beats paper.
Score: you 2 - 2 computer
Rock, paper, or scissors? rock
You played rock. Computer played scissors.
Round result: You win. Rock beats scissors.
Score: you 3 - 2 computer
You win the match!
Rematch? (y/n): n
Thanks for playing!
```

## Rules reference

Rock beats scissors. Paper beats rock. Scissors beat paper. The game uses the `BEATS` table in `rps.py` to decide each round.
