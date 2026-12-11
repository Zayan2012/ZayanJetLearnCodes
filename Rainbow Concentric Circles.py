import pgzrun


WIDTH = 500
HEIGHT = 500
TITLE = "Rainbow Concentric Circles"

RAINBOW_COLOURS = [
    (255,0,0),       # Red
    (255, 127, 0),   # Orange
    (255, 230, 0),   # Yellow
    (0, 180, 70),    # Green
    (0, 120, 255),   # Blue
    (75, 0, 130),    # Indigo
    (145, 70, 200),  # Violet
]

def draw():
    screen.fill((235, 245, 255))

    centre = (WIDTH // 2, HEIGHT // 2)
    radius = 175

    # Draw the largets circle first and the smallest circle last.
    for colour in RAINBOW_COLOURS:
        screen.draw.filled_circle(centre, radius, colour)
        radius -= 22

pgzrun.go()
