#Game 1 Number Guessing Game Levi Wickham & Blake Phillips

import random
number = random.randint(1, 100)
while True:
    guess=int(input("Guess a number between 1 and 100: "))
    if guess == number:
        print("Correct!")
        answer = input("Would you like to play again? (y/n)")
        if answer == "y":
            number = random.randint(1, 100)
            continue
        else:
         break
    elif guess < number:
        print("Higher")
    elif guess > number:
        print("Lower")

        