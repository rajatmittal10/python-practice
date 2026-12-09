from turtle import Turtle, Screen
import random

is_race_on = False
screen = Screen()
screen.setup(width=500, height=400)
user_bet = screen.textinput(title="Make your bet", prompt="Who will win the race? Enter the color:")

colors = ["red", "blue", "green", "yellow", "brown", "purple"]
y_positions = [-100, -60, -20, 20, 60, 100]
all_turtles = []

for turtle_index in range(6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[turtle_index])
    new_turtle.penup()
    new_turtle.goto(x=-230, y=y_positions[turtle_index])
    all_turtles.append(new_turtle)

if user_bet:  # Only start race if user enters a bet
    is_race_on = True

while is_race_on:
    for new_turtle in all_turtles:
        if new_turtle.xcor() > 230:
            is_race_on = False
            winning_color = new_turtle.pencolor()
            if winning_color == user_bet:
                print(f"You've won!:) The winner is {winning_color}.")
            else:
                print(f"oops:/ You lost. The winner is {winning_color}.")
            break  # stop checking after winner is found

        rand_distance = random.randint(0, 10)
        new_turtle.forward(rand_distance)

screen.exitonclick()
