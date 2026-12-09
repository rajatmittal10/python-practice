# from turtle import Turtle, Screen
# import random
#
# # Set the colormode to RGB using Screen.colormode()
# screen = Screen()
# screen.colormode(255)  # Set the colormode to RGB
#
# def random_color():
#     r = random.randint(0, 255)
#     g = random.randint(0, 255)
#     b = random.randint(0, 255)
#     return (r, g, b)  # Return the RGB tuple directly
#
# directions = [0, 90, 180, 270]
# walker = Turtle()
# walker.speed("fastest")
#
# for _ in range(200):
#     walker.color(random_color())  # Set the color to a random RGB value
#     walker.setheading(random.choice(directions))  # Choose a random direction
#     walker.forward(20)
#     walker.pensize(5)
#
# screen.exitonclick()






import turtle as t
import random


tim=t.Turtle()
t.colormode(255)
def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return (r, g, b)
for _ in range(100):
    tim.speed("fastest")
def draw_spirograph(size_of_gap):
    for _ in range (int(360/size_of_gap)):
     tim.color(random_color())
     tim.circle(100)
     tim.setheading(tim.heading()+size_of_gap)
draw_spirograph(5)
screen=t.Screen()
screen.exitonclick()



