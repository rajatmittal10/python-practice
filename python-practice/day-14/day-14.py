import random
import art
import game_data

print(art.logo)

Final_Score = 0
game_on = True

account_a = random.choice(game_data.data)
account_b = random.choice(game_data.data)

while game_on:
    if account_a == account_b:
        account_b = random.choice(game_data.data)

    print(f"\nCompare A: {account_a['name']}, a {account_a['description']}, from {account_a['country']}")
    print(art.vs)
    print(f"Against B: {account_b['name']}, a {account_b['description']}, from {account_b['country']}")

    answer = input("Who has more followers? Type 'a' or 'b': ").lower()

    a_followers = account_a["follower_count"]
    b_followers = account_b["follower_count"]

    if answer == "a":
        if a_followers > b_followers:
            Final_Score += 1
            print(art.logo)
            print(f"You're right! Current score: {Final_Score}")


        else:
            game_on = False
            print(f"Wrong! Final score: {Final_Score}")
    elif answer == "b":
        if b_followers > a_followers:
            Final_Score += 1
            print(art.logo)
            print(f"You're right! Current score: {Final_Score}")

        else:
            game_on = False
            print(f"Wrong! Final score: {Final_Score}")

