from turtle import Turtle
import random

# Car colors and speed constants
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10

# CarManager controls all the car behavior
class CarManager:
    def __init__(self):
        self.all_cars = []  # List to store all car objects
        self.car_speed = STARTING_MOVE_DISTANCE  # Start speed

    # Randomly create a new car and add it to the list
    def create_cars(self):
        random_chance = random.randint(1, 6)  # ~1 in 6 chance per frame
        if random_chance == 1:
            new_car = Turtle("square")
            new_car.color(random.choice(COLORS))  # Random color
            new_car.penup()
            new_car.shapesize(stretch_wid=1, stretch_len=2)  # Rectangle shape
            random_y = random.randint(-250, 250)  # Random vertical position
            new_car.goto(300, random_y)  # Start from the right edge
            self.all_cars.append(new_car)

    # Move all cars to the left
    def move_cars(self):
        for car in self.all_cars:
            car.backward(self.car_speed)

    # Increases the speed when level increases
    def level_up(self):
        self.car_speed += MOVE_INCREMENT
