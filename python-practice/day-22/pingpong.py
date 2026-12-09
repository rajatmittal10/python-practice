# ============================== #
#       🏓 PING PONG GAME 🏓     #
# ============================== #

# Step 1: Create the screen
# Step 2: Create and move the right paddle
# Step 3: Create the left paddle
# Step 4: Move both paddles with key controls
# Step 5: Detect collision with top and bottom walls, and make the ball bounce
# Step 6: Detect collision with paddles and bounce the ball back
# Step 7: Detect when a paddle misses the ball
# Step 8: Keep and display the score

from turtle import Screen
from paddle import Paddle  # Assuming you have a Paddle class in a separate file
from ball import Ball
from scoreboard import Scoreboard
import time
screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("🏓 Welcome to Ping Pong Mania! 🏓")
screen.tracer(0)
# Create paddles BEFORE using onkey
r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))
ball=Ball()
scoreboard=Scoreboard()
screen.listen()
screen.onkey(r_paddle.go_up, "Up")
screen.onkey(r_paddle.go_down, "Down")
screen.onkey(l_paddle.go_up, "w")
screen.onkey(l_paddle.go_down, "s")

game_is_on=True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    ball.move()
    if ball.ycor()>270 or ball.ycor()<-270:
        ball.bounce_y()
    if (ball.distance(r_paddle) < 50 and ball.xcor() > 310) or (ball.distance(l_paddle) < 50 and ball.xcor() < -310):
        ball.bounce_x()
    if ball.xcor()>380:
        time.sleep(0.1)
        ball.reset_position()
        scoreboard.l_point()

    if ball.xcor()<-380:
        time.sleep(0.1)
        ball.reset_position()
        scoreboard.r_point()
screen.exitonclick()








