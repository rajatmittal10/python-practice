from turtle import Turtle

# This class is used to keep track of score and high score
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0  # Score starts from 0

        # This reads the high score from the file
        with open("my_data.txt") as data:
            self.high_score = int(data.read())

        # Basic turtle setup to show the score on screen
        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto(0, 270)  # Show score at top of screen
        self.update_score()

    # This shows the score and high score on the screen
    def update_score(self):
        self.clear()
        self.goto(0, 270)
        self.write(f"Score: {self.score} High score: {self.high_score}", align="center", font=("Courier", 24, "normal"))

    # This resets the score and saves the high score if the current score is higher
    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            # This writes the new high score to the file
            with open("my_data.txt", mode="w") as data:
                data.write(f"{self.high_score}")

        self.score = 0
        self.update_score()

    # This increases the score when the snake eats food
    def increasing_score(self):
        self.score += 1
        self.update_score()

    # Uncomment this if you want to show "Game Over" text
    # def game_over(self):
    #     self.goto(0, 0)
    #     self.write("GAME OVER", align="center", font=("Courier", 24, "normal"))
