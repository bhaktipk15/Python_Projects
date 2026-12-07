import random

list = ["apple", "bear", "cat", "door", "egg", "file"]
word = random.choice(list)
display = "_"*len(word)

i = 6
while i!=0:

    print(display)
    if "_" not in display: 
            break
    print(f"You have {i} lives left")
    guess = input("Enter a letter: ")
    if guess in word:
        print("Good Job!! You guessed a letter correctly")
        while guess in word:
            index = word.index(guess)
            display = display[:index] + guess + display[index+1:]
            word = word[:index] + "_" + word[index+1:]
    else:
        print("Wrong! Try again.")
        i -= 1
        
if '_' in display:
    print("You lost the game. The word was: ", word)
else:
    print("Congratulations! You guessed the word: ", display)



        

