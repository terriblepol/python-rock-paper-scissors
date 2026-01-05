"""Консольная игра «Камень, ножницы, бумага»."""

from random import choice

OPTIONS = ("rock", "paper", "scissors")
WINNERS = {("rock", "scissors"), ("scissors", "paper"), ("paper", "rock")}


def winner(player: str, computer: str) -> str:
    if player == computer:
        return "draw"
    return "player" if (player, computer) in WINNERS else "computer"


def main() -> None:
    player = input("Choose rock, paper or scissors: ").strip().lower()
    if player not in OPTIONS:
        print("Unknown option")
        return
    computer = choice(OPTIONS)
    print(f"Computer: {computer}")
    print(f"Winner: {winner(player, computer)}")


if __name__ == "__main__":
    main()

