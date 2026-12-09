# from turtle import Turtle this is basically we importing the turtle
# timmy=Turtle() object = class
# print(timmy) normally printing the object having class it gives the output:<turtle.Turtle object at 0x000001C1CDDF78C0>
#  from turtle import Turtle ,Screen
# timmy=Turtle()
# print(timmy)
# timmy.shape("turtle")
# timmy.color("brown","green")
#  my_screen=Screen()
# timmy.forward(100)
# print(my_screen.canvheight)
# my_screen.exitonclick()
from tkinter import Menubutton

# from prettytable import PrettyTable
# table=PrettyTable()
# table.add_column("Pokemon Name", ["Pikachu", "Charmender", "Squirtle"])
#
# table.add_column("Type",["Electic","Fire","Water"])
# table.align="l"
#
# print(table)


# coffee_machine project by using oops:

from menu import Menu,MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
money_machine=MoneyMachine()
coffee_maker=CoffeeMaker()
menu=Menu()
is_on=True


# menuItem.name
# MenuItem.cost
# MenuItem.ingredients
coffee_maker.report()
money_machine.report()

# This loop keeps the coffee machine running until the user turns it off
while is_on:

    # Get the list of available drink options (e.g., espresso, latte, cappuccino)
    options = menu.get_items()

    # Ask the user what they would like to drink
    choice = input(f"What would you like to have: {options} ")

    # If the user types 'off', stop the machine
    if choice == "off":
        is_on = False

    # If the user types 'report', print the current status of resources and money
    elif choice == "report":
        coffee_maker.report()        # Shows water, milk, coffee left
        money_machine.report()       # Shows total money collected

    else:
        # Find the drink object based on user's choice (like details of espresso)
        drink = menu.find_drink(choice)
        print(drink)  # Optional: shows what drink object was returned

        # Check if resources are enough and if payment is successful
        if (coffee_maker.is_resource_sufficient(drink)) and (money_machine.make_payment(drink.cost)):

            # If both conditions are true, make the coffee
            coffee_maker.make_coffee(drink)





