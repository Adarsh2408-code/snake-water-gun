import random

CHOICES = {1: "Snake", 2: "Water", 3: "Gun"}
WINS = {1: 2, 2: 3, 3: 1}

def determine_winner(player, computer):
    if player == computer: return 0
    return 1 if WINS[player] == computer else -1

def play_game():
    player_score = computer_score = rounds = 0

    print("\n🎮 SNAKE WATER GUN | 1=Snake  2=Water  3=Gun | 'quit' to exit\n")

    while True:
        user_input = input("Your choice (1/2/3/ 'quit'): ").strip().lower()

        if user_input == "quit":
            print(f"\nGame Over — You: {player_score} | Computer: {computer_score} | Rounds: {rounds}")
            print("🎉 You win!" if player_score > computer_score else "💻 Computer wins!" if computer_score > player_score else "🤝 It's a tie!")
            return

        if user_input not in ("1", "2", "3"):
            print("Invalid input! Enter 1, 2, 3, or 'quit'.")
            continue

        player, computer = int(user_input), random.randint(1, 3)
        rounds += 1
        result = determine_winner(player, computer)

        print(f"\nRound {rounds}: You → {CHOICES[player]} | Computer → {CHOICES[computer]}")

        if result == 0:
            print("🤝 Tie!")
        elif result == 1:
            player_score += 1
            print("🎉 You win!")
        else:
            computer_score += 1
            print("💻 Computer wins!")

        print(f"Score — You: {player_score} | Computer: {computer_score}\n")

if __name__ == "__main__":
    play_game()