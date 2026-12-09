# Day 2 - Python Basics and Tip Calculator Project

# # String indexing and data types practice
# print("hello"[1])
# print("hello"[-1])
#
# street_name = "AbbeyRoad"
# print(street_name[4] + street_name[7])
#
# print(12 + 21)
#
# print(type(123))
# print(type(3.14))
# print(type("hello"))
# print(type(True))
# print(type(123_456))
#
# # Input from user and checking name length
# name_of_the_user = input("Enter your name: ")
# length_of_the_name = len(name_of_the_user)
# print("Name length: " + str(length_of_the_name))


# Tip Calculator Project
print("Welcome to the tip calculator!")

total_bill = float(input("What is the total bill? ₹"))
total_tip = int(input("What percent tip would you like to give? "))
total_people = int(input("How many people to split the bill? "))

bill_with_tip = total_bill + (total_tip / 100 * total_bill)
bill_per_person = round(bill_with_tip / total_people, 2)

print("Each person should pay: ₹" + str(bill_per_person))
