from turtle import Turtle

# Font styling
FONT = ("Courier", 24, "normal")

# Scoreboard shows current level and game over message
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 1  # Start from level 1
        self.color("black")
        self.penup()
        self.hideturtle()
        self.goto(-280, 260)  # Position at top-left
        self.update_score()   # Write initial score

    # Clears and rewrites the level number
    def update_score(self):
        self.clear()
        self.write(f"Level: {self.level}", align="left", font=FONT)

    # Increases level by 1 and updates display
    def increase_score(self):
        self.level += 1
        self.update_score()

    # Displays "GAME OVER" at the center of the screen
    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER", align="center", font=FONT)
