"""Rock Paper Scissors. Run with python rps.py."""

import random
import sys

MOVES = ("rock", "paper", "scissors")
BEATS = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}


def normalize(text):
    """Accept full move names or their first letters. Return None otherwise."""
    try:
        word = text.strip().lower()
    except AttributeError:
        return None
    shortcuts = {"r": "rock", "p": "paper", "s": "scissors"}
    move = shortcuts.get(word, word)
    return move if move in MOVES else None


def computer_move():
    """Choose each move with equal probability."""
    return random.choice(MOVES)


def decide(player, computer):
    """Return player, computer, or draw for a round."""
    if player not in BEATS or computer not in BEATS:
        raise ValueError("Both moves must be rock, paper, or scissors.")
    if player == computer:
        return "draw"
    return "player" if BEATS[player] == computer else "computer"


def play_match(wins_needed=3):
    """Play until someone reaches the target number of round wins."""
    if isinstance(wins_needed, bool) or not isinstance(wins_needed, int) or wins_needed < 1:
        raise ValueError("wins_needed must be a positive whole number.")
    player_wins = computer_wins = 0
    print(f"First to {wins_needed} round wins takes the match. Draws are played again.")
    while player_wins < wins_needed and computer_wins < wins_needed:
        player = normalize(input("Rock, paper, or scissors? ").strip())
        if player is None:
            print("Enter rock, paper, or scissors (r, p, or s).")
            continue

        computer = computer_move()
        outcome = decide(player, computer)
        print(f"You played {player}. Computer played {computer}.")
        if outcome == "draw":
            print("Round result: Draw.")
        elif outcome == "player":
            player_wins += 1
            print(f"Round result: You win. {player.title()} beats {computer}.")
        else:
            computer_wins += 1
            print(f"Round result: Computer wins. {computer.title()} beats {player}.")
        print(f"Score: you {player_wins} - {computer_wins} computer")

    return "player" if player_wins == wins_needed else "computer"


def main():
    print("=== Rock Paper Scissors ===")
    print("Rock beats scissors. Paper beats rock. Scissors beat paper.")
    while True:
        winner = play_match(wins_needed=3)
        print("You win the match!" if winner == "player" else "The computer wins the match.")

        while True:
            answer = input("Rematch? (y/n): ").strip().lower()
            if answer in {"y", "yes"}:
                print()
                break
            if answer in {"n", "no"}:
                print("Thanks for playing!")
                return 0
            print("Please answer y or n.")


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (EOFError, KeyboardInterrupt):
        print("\nGame ended. Thanks for playing.")
