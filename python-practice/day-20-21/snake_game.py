# Making a snake game:
# 1. we have to make a snake body
# 2. we have to move the snake
# 3. control the snake
# 4. detect collision with food
# 5. create a scorecard
# 6. detect collision with wall
# 7. detect collision with tail

import turtle
from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time


screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("🐍 Welcome to the Snake Game! 🐍")
screen.tracer(0)


snake=Snake()
food=Food()
scoreboard=Scoreboard()
screen.listen()
screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

# Add WASD support:
screen.onkey(snake.up, "w")
screen.onkey(snake.down, "s")
screen.onkey(snake.left, "a")
screen.onkey(snake.right, "d")

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()
    #     collision with food
    if snake.head.distance(food)<15:
        food.refresh()
        snake.extend()
        scoreboard.increasing_score()

    #         Detect with collision
    if snake.head.xcor()>280 or  snake.head.xcor()<-280 or  snake.head.ycor()>280 or  snake.head.xcor() <- 280:
        # game_is_on = False
        # scoreboard.game_over()
        scoreboard.reset()
        snake.reset()

        for segments in snake.segments[1:]:
            if snake.head.distance(segments)<10:
                scoreboard.reset()
                snake.reset()
                # game_is_on=False
                # # scoreboard.game_over()



screen.exitonclick()
