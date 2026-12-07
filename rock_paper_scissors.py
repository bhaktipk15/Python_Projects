import random

choices = ["rock", "paper", "scissor"]
user_score = 0
comp_score = 0

for i in range(3):
    comp_choice = random.choice(choices)
    user_choice = input('Enter "rock", "paper", or "scissor":  ')
    user_choice = user_choice.lower();

    if user_choice == comp_choice:
        print(f"{user_choice} vs {comp_choice}")
        print("It's a tie!!!")
    elif user_choice not in choices:
        print("Invalid input.")
        continue
    else:
        print(f"{user_choice} vs {comp_choice}")
        if (user_choice == "rock" and comp_choice == "scissor") or (user_choice == "paper" and comp_choice == "rock") or (user_choice == "scissor" and comp_choice == "paper"):
            print("You win!!!")
            user_score += 1
        else:
            print("You Lose!!!")
            comp_score += 1

if user_score > comp_score:
    print("You won the tournament!!!")
elif user_score < comp_score:
    print("You lost the tournament!!!")
else:
    print("The tournament is a tie!!!")