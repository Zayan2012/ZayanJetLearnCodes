import pgzrun

WIDTH = 700
HEIGHT = 450
TITLE = "Animated Sun and Clouds"

sun_x = 50
sun_y = 80

def draw_cloud(x,y):
    """Draw one cloud using overlapping circles."""
    cloud_colour = (255, 255, 255)
    screen.draw.filled_circle((x,y), 25, cloud_colour)
    screen.draw.filled_circle((x + 30, y - 15), 30, cloud_colour)
    screen.draw.filled_circle((x + 60, y), 25, cloud_colour)
    screen.draw.filled_circle((x + 30, y + 10), 30, cloud_colour)

def draw():
    screen.fill((120, 200, 255))

    # Draw the moving sun.
    screen.draw.filled_circle((sun_x, sun_y), 40, (255, 220, 40))

    # Draw two static clouds
    draw_cloud(150, 130)
    draw_cloud(460, 100)

    # Draw the grass
    screen.draw.filled_rect(Rect((0, 350), (WIDTH, 100)), (80, 180, 80))



def update():
    """Move the sun slowly from left to right."""
    global sun_x

    sun_x += 1

    # Move the sun back to the left after it leaves the screen.
    if sun_x - 40 > WIDTH:
        sun_x = -40


pgzrun.go()















