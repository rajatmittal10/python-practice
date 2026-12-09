# scopes:Local scope vs global scope
# local scope:
# def drink_portion():
#     portion_strength=2
#     print(portion_strength)
#
# drink_portion()
# print(portion_strength) this error come because we have not defined the this earlier

# global scope:
portion_strength=10
# def drink_portion():
#     portion_strength=2
#     print(portion_strength)
#
# drink_portion()
# print(portion_strength)
# it doesnt give the error because we earlier defined it





# number guessing game:
import random

print("Welcome to the number guessing game!")
print("I'm thinking of a number from 1 to 100.")

difficulty = input("Type 'easy' or 'hard': ")
number = random.randint(1, 100)

if difficulty == "easy":
    attempts = 10
else:
    attempts = 5

for i in range(attempts, 0, -1):
    print(f"\nYou have {i} attempts remaining.")
    guess = int(input("Guess the number:\n"))

    if guess == number:
        print(f"🎉 You got it! The number was {number}.")
        break
    elif guess < number:
        print("Too low.")
    else:
        print("Too high.")
else:
    print(f"💥 You've run out of attempts. The number was {number}.")
