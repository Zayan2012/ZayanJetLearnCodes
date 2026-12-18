import pgzrun
from random import randint

TITLE = "Good Shot"
WIDTH = 600
HEIGHT = 600

message = ""

alien = Actor("alien")

# Pygame Zero calls draw() to update
def draw():
    # screen is another built-in Pygame Zero Object
    screen.clear()
    screen.fill((128, 0, 0))
    alien.draw()
    screen.draw.text(message, center = (400,10), fontsize = 30)

def place_alien():
    alien.x = randint(50, WIDTH - 50)
    alien.y = randint(50, HEIGHT - 50)


def on_mouse_down(pos):
    global message

    if alien.collidepoint(pos):
        message = "Good Shot"
        place_alien()
    else:
        message = "You missed"

# Start the game by placing the alien at a random position.
place_alien()
pgzrun.go()
