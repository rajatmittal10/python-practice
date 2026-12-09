# programming_dictionary = {
#     "Bug": "An error that prevents in the code while running the code",
#     "Function": "a piece of code you can call over and over again",
#     "Loop": "the action of doing something again and again"
# }

# print(programming_dictionary["Bug"])

# programming_dictionary["loop:"]="the action of doing something again and again"
# print(programming_dictionary)
# for letter in programming_dictionary:
#     print(letter)
#     print(programming_dictionary["Bug"],["Function"],["Loop"])

# nesting list
# travel_log={
# "France":['germany','paris','berlin'],
# }
# print(travel_log["France"][1])
# nested_list=["a","b",["c","d"]]
# print(nested_list[2])

# travel_log={
#     "france":{
#
# "cities_visited":["paris","lille","dijon"],
# "time_visted":"3"
#     },
#     "germany":{
#     "cities_visited":["berlin","hamburg"],
# "time_visited":"2"
#
# }
# }
# print(travel_log["france"]["cities_visited"][2])


# auction game:
logo = r'''
                         ___________
                         \         /
                          )_______(
                          |"""""""|_.-._,.---------.,_.-._
                          |       | | |               | | ''-.
                          |       |_| |_             _| |_..-'
                          |_______| '-' `'---------'` '-'
                          )"""""""(
                         /_________\\
                       .-------------.
                      /_______________\\
'''

print(logo)

def bidder(bidding_dictionary):
    winning = ""
    highest_bid = 0
    for bidder in bidding_dictionary:
        bid_amount = bidding_dictionary[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winning = bidder
    print(f"the highest bidder is {winning}, with the amount {highest_bid}")

bids = {}
bit_giver = input("Name of the person who wants to give the bit:\n")
bit_price = int(input("How much bit you want to start with:\n"))
bids[bit_giver] = bit_price

continue_bidding = True
while continue_bidding:
    should_continue = input("if there are any other bidders tap 'yes', if not tap 'no':\n")
    if should_continue == "no":
        continue_bidding = False
        bidder(bids)
    elif should_continue == "yes":
        bit_giver = input("Name of the person who wants to give the bit:\n")
        bit_price = int(input("How much bit you want to start with:\n"))
        bids[bit_giver] = bit_price
        bids[bit_giver] = bit_price
        print("\n" * 30)








