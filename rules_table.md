# Rules

## The 9 combinations
| You | Computer | Result |
|---|---|---|
| rock | rock | draw |
| rock | paper | computer wins (paper covers rock) |
| rock | scissors | you win (rock breaks scissors) |
| paper | rock | you win |
| paper | paper | draw |
| paper | scissors | computer wins (scissors cut paper) |
| scissors | rock | computer wins |
| scissors | paper | you win |
| scissors | scissors | draw |

## Best of 5 (as used in the starter and the tests)
The first to win 3 rounds wins the match. Draws are played again, so a match can be longer than 5 rounds.
Show the score after every round.

## A rules dictionary (example for a DIFFERENT game)
In an "elements" game, water beats fire, fire beats grass and grass beats water:

```python
BEATS = {"water": "fire", "fire": "grass", "grass": "water"}

def decide(a, b):
    if a == b:
        return "draw"
    return "a" if BEATS[a] == b else "b"
```
One dictionary replaces six if statements, and adding a move means adding one line.
