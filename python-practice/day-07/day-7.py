import random

stages = [
    '''
      +---+
      |   |
      O   |
     /|\\  |
     / \\  |
          |
    =========
    ''',
    '''
      +---+
      |   |
      O   |
     /|\\  |
     /    |
          |
    =========
    ''',
    '''
      +---+
      |   |
      O   |
     /|\\  |
          |
          |
    =========
    ''',
    '''
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    ''',
    '''
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    ''',
    '''
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    ''',
    '''
      +---+
      |   |
          |
          |
          |
          |
    =========
    '''
]

print("Welcome to the Hangman game")
words = ('apple', 'banana', 'python', 'camel')
chosen_word = random.choice(words)
print(chosen_word)

placeholder = ""
for position in range(len(chosen_word)):
    placeholder += "_"
print(placeholder)

game_over = False
correct_letter = []
lives = 6

while not game_over:
    guess = input("Choose a letter: ").lower()
    display = ""

    if guess not in chosen_word:
        lives -= 1
        print(f"Wrong guess! Lives left: {lives}")
        print(stages[6 - lives])

    for letter in chosen_word:
        if letter == guess or letter in correct_letter:
            display += letter
        else:
            display += "_"

    if guess in chosen_word and guess not in correct_letter:
        correct_letter.append(guess)

    print(display)

    if "_" not in display:
        game_over = True
        print("You win!")

    if lives == 0:
        game_over = True
        print("You lost! The chosen word was", chosen_word)
