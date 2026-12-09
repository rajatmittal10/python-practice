from turtle import Turtle

# Constants for position and movement
STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280

# Player is the turtle that moves up to cross the road
class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")  # Turtle shape
        self.setheading(90)   # Face upward
        self.color("black")
        self.penup()  # Don't draw lines
        self.go_to_start()  # Start at the bottom

    # Moves the turtle upward when key is pressed
    def go_up(self):
        self.forward(MOVE_DISTANCE)

    # Sends the turtle back to start position
    def go_to_start(self):
        self.goto(STARTING_POSITION)

    # Checks if turtle reached the top
    def is_player_on_finish_line(self):
        return self.ycor() > FINISH_LINE_Y
