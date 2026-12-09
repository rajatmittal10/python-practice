from turtle import Turtle

# Starting positions for the 3-part snake
STARTING_POSITION = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20  # How far the snake moves each step

# Directions (angles in degrees)
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

# 🐍 Snake class - creates, moves, and controls the snake
class Snake:
    def __init__(self):
        self.segments = []         # List to store all parts of the snake
        self.create_snake()        # Build the initial 3-segment snake
        self.head = self.segments[0]  # First segment is the head

    # 🔧 Create the initial snake by adding segments
    def create_snake(self):
        for position in STARTING_POSITION:
            self.add_segment(position)

    # ➕ Add one segment at a specific position
    def add_segment(self, position):
        new_segment = Turtle(shape="circle")
        new_segment.color("white")
        new_segment.penup()       # So it doesn't draw lines
        new_segment.goto(position)
        self.segments.append(new_segment)

    # 🔄 Reset the snake (e.g., after collision or restart)
    def reset(self):
        for seg in self.segments:
            seg.goto(1000, 1000)  # Move old segments out of view
        self.segments.clear()     # Empty the list
        self.create_snake()       # Rebuild the snake
        self.head = self.segments[0]

    # 🐍 Add a new segment to the tail (when snake eats food)
    def extend(self):
        self.add_segment(self.segments[-1].position())  # Adds at last segment's position

    # 🚶 Moves the snake forward
    def move(self):
        # Move each segment to the position of the one in front of it
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)
        self.head.forward(MOVE_DISTANCE)  # Move head forward

    # ⬆️ Change direction to UP (but not allowed if going DOWN)
    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    # ⬇️ Change direction to DOWN (but not allowed if going UP)
    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    # ⬅️ Change direction to LEFT (but not allowed if going RIGHT)
    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    # ➡️ Change direction to RIGHT (but not allowed if going LEFT)
    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)
