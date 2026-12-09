# print("welcome to the ticket counter")
# ticket=int(input("enter no of ticket 5:"))
# if ticket>=2:
#     print("give ticket")
# else:
#     # print("no tickets")

# modulo operator
# number_to_check=int(input("Enter your number "))
# if number_to_check % 2==0 :
#     print("syetem")
# else:
#     print("no system")
# ticket=int(input("hello ji welcome to the cinema"))
# if ticket >= 10:
#   print("ticket mil jyegi")
#   age =int(input("enter your age "))


# if age>=18:
#    print("eligible for movies")
# else:
#     print("not eligible")
# else:
# ticket = int(input("Hello ji, welcome to the cinema: "))
# bill=0
# if ticket >= 10:
#     bill=12
#     print("Ticket mil jyegi")
#     age = int(input("Enter your age: "))

#     if age >= 18:
#         bill=12
#         print("Eligible for movies")
#     else:
#         print("Not eligible")
# want_popcorn=input("you want popcorn")
# if want_popcorn =="y":
#  bill+=3

# else:
#     print("No tickets")
#
# Welcome message
input("Welcome to Pizza Shop! Press Enter to continue.")

# Initial bill amount
Bill = 0

# Asking user for pizza size
size = input("What size pizza do you want? (S/M/L): ")

# Checking size and updating Bill
if size == "S":
    Bill += 15
elif size == "M":
    Bill += 20
elif size == "L":
    Bill += 23
else:
    print("Invalid size selected. Exiting...")
    exit()  # Stops execution if size is invalid

# Asking for additional toppings
want_pepperoni = input("Do you want to add pepperoni? (Y/N): ")
if want_pepperoni == "Y":
    Bill += 3

want_cheese = input("Do you want to add extra cheese? (Y/N): ")
if want_cheese == "Y":
    Bill += 2

# Display final bill
print(f"Your final bill is: ${Bill}")



