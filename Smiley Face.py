
import pgzrun

WIDTH = 400
HEIGHT = 400

def draw():
    screen.fill("lightblue")

    # Face
    screen.draw.filled_circle((200, 200), 100, "orange")

    # Eyes
    screen.draw.filled_circle((165, 170), 12, "blue")
    screen.draw.filled_circle((235, 170), 12, "blue")

    # Smile
    screen.draw.line((160, 230), (180, 250), "black")
    screen.draw.line((180, 250), (220, 250), "black")
    screen.draw.line((220, 250), (240, 230), "black")

pgzrun.go()

