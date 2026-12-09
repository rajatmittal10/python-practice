# blackjack project :{ in this game a user have to draw the cards and the computer have to draw the cards by
# by which we have to see whose closer to 21 if user then user wins or computer wins if not user}
import random

import random

# This is the logo that will be shown at the start of the game
logo = r'''
.------.            _     _            _    _            _    
|A_  _ |.          | |   | |          | |  (_)          | |   
|( \/ )| _____     | |__ | | __ _  ___| | ___  __ _  ___| | __
| \  / ||____ |    | '_ \| |/ _` |/ __| |/ / |/ _` |/ __| |/ /
|  \/ A|     |    | |_) | | (_| | (__|   <| | (_| | (__|   < 
`-----' |_____|    |_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\\
                                      _/ |                  
                                     |__/     
'''

# This function gives a random card from the deck
def deal_cards():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]  # 11 is Ace, 10 is used for 10, Jack, Queen, King
    card = random.choice(cards)  # Randomly choose one card from the list
    return card

# This function calculates the score of the cards
def calculate_score(cards):
    # If the total is 21 and only 2 cards are there (like [11, 10]), it's a blackjack
    if sum(cards) == 21 and len(cards) == 2:
        return 0

    # If the score is more than 21 and an Ace is present, change Ace (11) to 1
    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)

    return sum(cards)  # Return the total score

# This function compares the user's score and the computer's score and gives the result
def compare(u_score, c_score):
    if u_score == c_score:
        return "Draw 😐"
    elif c_score == 0:
        return "Lose, opponent has Blackjack 😱"
    elif u_score == 0:
        return "Win with a Blackjack 😎"
    elif u_score > 21:
        return "You went over. You lose 😭"
    elif c_score > 21:
        return "Opponent went over. You win 😁"
    elif u_score > c_score:
        return "You win 🙂"
    else:
        return "You lose 😤"

# This is the main function where the game is played
def play_game():
    print(logo)  # Show the logo when the game starts

    # Create two lists to store cards for the user and the computer
    user_card = []
    computer_card = []
    user_score = -1
    computer_score = -1

    # Give 2 cards to both the user and the computer
    for _ in range(2):
        user_card.append(deal_cards())
        computer_card.append(deal_cards())

    is_game_over = False  # This will become True when the game ends

    # Keep playing until the game is over
    while not is_game_over:
        # Calculate the scores
        user_score = calculate_score(user_card)
        computer_score = calculate_score(computer_card)

        # Show user's cards and score
        print(f"Your cards: {user_card}, current score: {user_score}")
        # Show only one card of the computer
        print(f"Computer's first card: {computer_card[0]}")

        # Check if the game should end (blackjack or user went over 21)
        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over = True
        else:
            # Ask user if they want another card
            user_should_deal = input('Tap "yes" to draw another card or tap "no" to pass: ')
            if user_should_deal == "yes":
                user_card.append(deal_cards())
            else:
                is_game_over = True

    # Computer draws cards until score is 17 or more (but not if it already has blackjack)
    while computer_score != 0 and computer_score < 17:
        computer_card.append(deal_cards())
        computer_score = calculate_score(computer_card)

    # Show final results
    print(f"Your final hand: {user_card}, final score: {user_score}")
    print(f"Computer's final hand: {computer_card}, final score: {computer_score}")
    print(compare(user_score, computer_score))  # Show who won

# Start the game loop
while input('You want to continue to play? Tap "yes", if not tap "no": ') == "yes":
    print("\n" * 20)  # Just clears the screen by printing empty lines
    play_game()
