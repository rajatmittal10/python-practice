import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

# Create game window
screen = Screen()
screen.setup(width=600, height=600)  # Set screen size
screen.tracer(0)  # Turn off automatic screen updates for smoother animation

# Create player, car manager, and scoreboard
player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

# Make the game listen to key press (once only)
screen.listen()
screen.onkey(player.go_up, "Up")  # When "Up" arrow is pressed, player moves up

# Start the game loop
game_is_on = True
while game_is_on:
    time.sleep(0.1)  # Small delay to slow down game speed
    screen.update()  # Manually update the screen each loop

    car_manager.create_cars()  # Randomly create new cars
    car_manager.move_cars()    # Move all cars forward (to the left)

    # Check if any car hits the player
    for car in car_manager.all_cars:
        if car.distance(player) < 20:
            game_is_on = False  # End the game
            scoreboard.game_over()  # Show "GAME OVER"

    # Check if player has reached the top (finish line)
    if player.is_player_on_finish_line():
        player.go_to_start()  # Reset turtle to bottom
        car_manager.level_up()  # Make cars move faster
        scoreboard.increase_score()  # Update level display
