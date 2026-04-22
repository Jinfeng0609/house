import simplegui

def draw_handler(canvas):
    # Sun
    canvas.draw_circle((500, 100), 50, 2, "Orange", "Yellow")

    # Tree trunk
    canvas.draw_polygon([(80, 400), (110, 400), (110, 500), (80, 500)],
                        2, "Black", "Brown")
    # Tree leaves
    canvas.draw_circle((95, 380), 45, 2, "Black", "Green")

    # Ground
    canvas.draw_polygon([(0, 500), (600, 500), (600, 600), (0, 600)],
                        2, "Black", "Green")

    # ---- 3D House ----
    # Front wall
    canvas.draw_polygon([(200, 350), (400, 350), (400, 500), (200, 500)],
                        2, "Black", "Tan")

    # Right side wall (3D depth)
    canvas.draw_polygon([(400, 350), (460, 300), (460, 450), (400, 500)],
                        2, "Black", "Peru")

    # Front roof triangle
    canvas.draw_polygon([(200, 350), (300, 250), (400, 350)],
                        2, "Black", "Red")

    # Right roof slope
    canvas.draw_polygon([(400, 350), (300, 250), (360, 200), (460, 300)],
                        2, "Black", "Maroon")

    # Door
    canvas.draw_polygon([(270, 420), (310, 420), (310, 500), (270, 500)],
                        2, "Black", "Brown")
    # Door knob
    canvas.draw_circle((302, 460), 3, 2, "Gold", "Gold")

    # Window (front)
    canvas.draw_polygon([(215, 380), (255, 380), (255, 410), (215, 410)],
                        2, "Black", "LightBlue")
    canvas.draw_line((235, 380), (235, 410), 2, "Black")
    canvas.draw_line((215, 395), (255, 395), 2, "Black")

    # Window (front, second)
    canvas.draw_polygon([(335, 380), (375, 380), (375, 410), (335, 410)],
                        2, "Black", "LightBlue")
    canvas.draw_line((355, 380), (355, 410), 2, "Black")
    canvas.draw_line((335, 395), (375, 395), 2, "Black")


frame = simplegui.create_frame('Testing', 600, 600)
frame.set_canvas_background("SkyBlue")
frame.set_draw_handler(draw_handler)
frame.start()
