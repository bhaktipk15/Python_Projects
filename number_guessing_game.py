import random

num = random.randint(1,100)

for i in range(10):
    guess = int(input("Enter your guess: "))   
    if guess==num:
        print("Correct!!")
        break
    elif guess>num:
        print("Too High")
    else:
        print("Too Low")
if guess!=num:
    print(f"You failed! The number was {num}.")
         

