import random

CHOICES = ["rock", "paper", "scissors"]

BEATS = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}

def get_winner(player, computer):
    if player == computer:
        return "tie"
    if BEATS[player] == computer:
        return "player"
    return "computer"

def play():
    print("\nRock Paper Scissors")
    print("=" * 20)
    player_score = 0
    computer_score = 0

    while True:
        print(f"\nScore — You: {player_score}  Computer: {computer_score}")
        choice = input("Enter rock, paper, scissors, or q to quit: ").strip().lower()

        if choice == "q":
            print(f"\nFinal Score — You: {player_score}  Computer: {computer_score}")
            break

        if choice not in CHOICES:
            print("Invalid choice. Try again.")
            continue

        computer = random.choice(CHOICES)
        print(f"Computer chose: {computer}")

        result = get_winner(choice, computer)
        if result == "tie":
            print("It's a tie!")
        elif result == "player":
            print("You win!")
            player_score += 1
        else:
            print("Computer wins!")
            computer_score += 1

if __name__ == "__main__":
    play()
