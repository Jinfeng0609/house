import simplegui
import math

WIDTH = 600
HEIGHT = 600

# Animation state: a frame counter that drives the sun/moon position.
time = 0

# Frames it takes for the sun (or moon) to traverse the sky once.
TRAVERSE_FRAMES = 400

# Pre-computed star positions for the night sky.
STARS = [(40, 60), (95, 110), (150, 45), (210, 90), (275, 55),
         (340, 100), (400, 40), (465, 95), (530, 60), (575, 110),
         (70, 180), (175, 210), (290, 175), (415, 200), (505, 175),
         (130, 270), (245, 250), (360, 285), (475, 260), (560, 290)]


def sky_position(progress):
    # Parametric arc across the sky: enters from the left, exits on the right,
    # peaking near the top of the canvas at progress = 0.5.
    x = -80 + progress * (WIDTH + 160)
    y = 320 - math.sin(progress * math.pi) * 240
    return x, y


def draw_house(canvas):
    # Ground
    canvas.draw_polygon([(0, 400), (600, 400), (600, 600), (0, 600)],
                        2, "Black", "Green")

    # Front wall
    canvas.draw_polygon([(200, 350), (400, 350), (400, 500), (200, 500)],
                        2, "Black", "tan")

    # Right side wall and garage
    canvas.draw_polygon([(400, 350), (460, 300), (460, 450), (400, 500)],
                        2, "Black", "grey")
    canvas.draw_polygon([(400, 350), (460, 300), (580, 300), (520, 350)],
                        2, "Black", "grey")
    canvas.draw_polygon([(580, 300), (520, 350), (520, 495), (580, 445)],
                        2, "Black", "grey")
    canvas.draw_polygon([(520, 449), (520, 495), (400, 500), (460, 450)],
                        2, "Black", "grey")
    canvas.draw_polygon([(460, 350), (518, 350), (519, 449), (459, 450)],
                        1, "Black", "grey")

    # Roofs
    canvas.draw_polygon([(200, 350), (300, 250), (400, 350)],
                        2, "Black", "darkred")
    canvas.draw_polygon([(400, 350), (300, 250), (360, 200), (460, 300)],
                        2, "Black", "darkred")

    # Door
    canvas.draw_polygon([(270, 420), (310, 420), (310, 500), (270, 500)],
                        2, "Black", "Brown")
    canvas.draw_circle((302, 460), 3, 2, "Gold", "Gold")

    # Windows
    canvas.draw_polygon([(215, 380), (255, 380), (255, 410), (215, 410)],
                        2, "Black", "LightBlue")
    canvas.draw_line((235, 380), (235, 410), 2, "Black")
    canvas.draw_line((215, 395), (255, 395), 2, "Black")

    canvas.draw_polygon([(335, 380), (375, 380), (375, 410), (335, 410)],
                        2, "Black", "LightBlue")
    canvas.draw_line((355, 380), (355, 410), 2, "Black")
    canvas.draw_line((335, 395), (375, 395), 2, "Black")

    # Tree
    canvas.draw_polygon([(80, 400), (110, 400), (110, 500), (80, 500)],
                        2, "Black", "Brown")
    canvas.draw_circle((95, 380), 45, 2, "Black", "Green")

    # Chimney
    canvas.draw_polygon([(430, 220), (410, 220), (410, 290), (430, 290)],
                        2, "Black", "darkred")


def draw_handler(canvas):
    global time

    # Two phases per full cycle: 0 = sun (day), 1 = moon (night).
    cycle_length = 2 * TRAVERSE_FRAMES
    phase_frame = time % cycle_length
    is_day = phase_frame < TRAVERSE_FRAMES
    progress = (phase_frame % TRAVERSE_FRAMES) / float(TRAVERSE_FRAMES)

    # Sky background (drawn each frame so the color can change).
    sky_color = "SkyBlue" if is_day else "MidnightBlue"
    canvas.draw_polygon([(0, 0), (WIDTH, 0), (WIDTH, HEIGHT), (0, HEIGHT)],
                        1, sky_color, sky_color)

    # Stars only at night.
    if not is_day:
        for sx, sy in STARS:
            canvas.draw_circle((sx, sy), 1.5, 1, "White", "White")

    # Sun or moon traversing the sky.
    body_x, body_y = sky_position(progress)
    if is_day:
        canvas.draw_circle((body_x, body_y), 50, 2, "Orange", "Yellow")
    else:
        canvas.draw_circle((body_x, body_y), 40, 2, "LightGray", "White")
        # A few craters for texture.
        canvas.draw_circle((body_x - 12, body_y - 8), 5, 1, "DarkGray", "LightGray")
        canvas.draw_circle((body_x + 10, body_y + 6), 4, 1, "DarkGray", "LightGray")
        canvas.draw_circle((body_x - 4, body_y + 15), 3, 1, "DarkGray", "LightGray")

    draw_house(canvas)

    time += 1


frame = simplegui.create_frame('Testing', WIDTH, HEIGHT)
frame.set_canvas_background("SkyBlue")
frame.set_draw_handler(draw_handler)
frame.start()
