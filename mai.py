import random

moves = ["rock", "paper", "scissors"]

player_score = 0
ai_score = 0

print("Rock Paper Scissors Game")
print("Type rock, paper, scissors or exit to quit.\n")

while True:
    player = input("Your move: ").lower()

    if player == "exit":
        print("Game ended.")
        break

    if player not in moves:
        print("Invalid move. Try again.")
        continue

    ai = random.choice(moves)
    print("AI chose:", ai)

    if player == ai:
        print("It's a tie!")

    elif (player == "rock" and ai == "scissors") or \
         (player == "scissors" and ai == "paper") or \
         (player == "paper" and ai == "rock"):
        print("You win!")
        player_score += 1

    else:
        print("AI wins!")
        ai_score += 1

    print(f"Score -> You: {player_score} | AI: {ai_score}\n")