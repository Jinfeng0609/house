import simplegui
import math


def draw_handler(canvas):
    # Sky gradient (drawn as horizontal strips)
    for i in range(30):
        r = max(90, 170 - i * 2)
        g = max(140, 210 - i)
        b = 255
        color = 'rgb(' + str(r) + ', ' + str(g) + ', ' + str(b) + ')'
        canvas.draw_polygon(
            [(0, i * 15), (600, i * 15), (600, (i + 1) * 15), (0, (i + 1) * 15)],
            1, color, color,
        )

    # Sun with rays
    for i in range(16):
        angle = i * math.pi / 8
        x1 = 500 + math.cos(angle) * 60
        y1 = 100 + math.sin(angle) * 60
        x2 = 500 + math.cos(angle) * 82
        y2 = 100 + math.sin(angle) * 82
        canvas.draw_line((x1, y1), (x2, y2), 4, 'Yellow')
    canvas.draw_circle((500, 100), 55, 2, 'Orange', 'rgb(255, 220, 80)')
    canvas.draw_circle((500, 100), 45, 1, 'rgb(255, 230, 120)', 'rgb(255, 240, 150)')

    # Clouds
    def draw_cloud(cx, cy):
        canvas.draw_circle((cx, cy), 18, 1, 'White', 'White')
        canvas.draw_circle((cx + 22, cy - 6), 22, 1, 'White', 'White')
        canvas.draw_circle((cx + 44, cy), 18, 1, 'White', 'White')
        canvas.draw_circle((cx + 22, cy + 8), 18, 1, 'White', 'White')

    draw_cloud(80, 90)
    draw_cloud(260, 55)

    # Rolling hills in the background
    canvas.draw_polygon(
        [(0, 440), (120, 400), (260, 430), (400, 395), (540, 425), (600, 410),
         (600, 470), (0, 470)],
        1, 'rgb(50, 120, 60)', 'rgb(90, 160, 90)',
    )

    # Grass ground
    canvas.draw_polygon(
        [(0, 460), (600, 460), (600, 600), (0, 600)],
        1, 'rgb(40, 110, 40)', 'rgb(80, 175, 75)',
    )

    # Stone path leading to the door
    canvas.draw_polygon(
        [(235, 500), (305, 500), (345, 600), (195, 600)],
        1, 'rgb(100, 95, 85)', 'rgb(185, 175, 150)',
    )
    # Path stones
    for y in range(505, 600, 18):
        t = (y - 505) / 95.0
        left = 235 + (195 - 235) * t
        right = 305 + (345 - 305) * t
        canvas.draw_line((left + 5, y), (right - 5, y), 2, 'rgb(110, 105, 95)')

    # ---- 3D House ----
    # Depth offset vector for isometric projection
    dx, dy = 60, -42

    # Front wall corners
    fx1, fy1 = 160, 350  # top-left
    fx2, fy2 = 340, 350  # top-right
    fx3, fy3 = 340, 500  # bottom-right
    fx4, fy4 = 160, 500  # bottom-left

    # Back wall corners (offset)
    bx1, by1 = fx1 + dx, fy1 + dy
    bx2, by2 = fx2 + dx, fy2 + dy
    bx3, by3 = fx3 + dx, fy3 + dy

    # Right side wall (3D depth face) - drawn darker for shading
    canvas.draw_polygon(
        [(fx2, fy2), (bx2, by2), (bx3, by3), (fx3, fy3)],
        2, 'Black', 'rgb(170, 110, 75)',
    )

    # Front wall
    canvas.draw_polygon(
        [(fx1, fy1), (fx2, fy2), (fx3, fy3), (fx4, fy4)],
        2, 'Black', 'rgb(220, 155, 110)',
    )

    # Roof peaks
    peak_front = (250, 240)
    peak_back = (peak_front[0] + dx, peak_front[1] + dy)

    # Right roof slope (shaded darker)
    canvas.draw_polygon(
        [(fx2, fy2), peak_front, peak_back, (bx2, by2)],
        2, 'Black', 'rgb(110, 40, 35)',
    )

    # Front roof gable triangle
    canvas.draw_polygon(
        [(fx1, fy1), peak_front, (fx2, fy2)],
        2, 'Black', 'rgb(155, 60, 50)',
    )

    # Roof trim along the front edge
    canvas.draw_line((fx1, fy1), peak_front, 4, 'rgb(80, 30, 25)')
    canvas.draw_line(peak_front, (fx2, fy2), 4, 'rgb(80, 30, 25)')

    # Chimney on the right roof slope (3D box)
    cx, cy = 300, 265
    cw, ch = 22, 45
    # Front face
    canvas.draw_polygon(
        [(cx, cy), (cx + cw, cy), (cx + cw, cy + ch), (cx, cy + ch)],
        2, 'Black', 'rgb(150, 80, 60)',
    )
    # Right face
    canvas.draw_polygon(
        [(cx + cw, cy), (cx + cw + 12, cy - 9), (cx + cw + 12, cy + ch - 9), (cx + cw, cy + ch)],
        2, 'Black', 'rgb(110, 55, 40)',
    )
    # Top face
    canvas.draw_polygon(
        [(cx, cy), (cx + cw, cy), (cx + cw + 12, cy - 9), (cx + 12, cy - 9)],
        2, 'Black', 'rgb(90, 45, 30)',
    )
    # Smoke curl
    canvas.draw_circle((cx + 15, cy - 20), 8, 1, 'rgb(200, 200, 200)', 'rgb(230, 230, 230)')
    canvas.draw_circle((cx + 25, cy - 34), 10, 1, 'rgb(210, 210, 210)', 'rgb(240, 240, 240)')
    canvas.draw_circle((cx + 18, cy - 52), 12, 1, 'rgb(220, 220, 220)', 'rgb(245, 245, 245)')

    # Door with 3D inset frame
    canvas.draw_polygon(
        [(225, 415), (275, 415), (275, 500), (225, 500)],
        2, 'rgb(60, 30, 15)', 'rgb(95, 55, 30)',
    )
    canvas.draw_polygon(
        [(230, 420), (270, 420), (270, 500), (230, 500)],
        2, 'Black', 'rgb(120, 70, 35)',
    )
    # Door panels
    canvas.draw_line((250, 422), (250, 498), 2, 'rgb(70, 40, 20)')
    canvas.draw_line((232, 458), (268, 458), 2, 'rgb(70, 40, 20)')
    # Door knob
    canvas.draw_circle((262, 462), 3, 1, 'Black', 'Gold')

    # Window helper for the front face
    def draw_window(x, y, w=34, h=32):
        # Frame
        canvas.draw_polygon(
            [(x - 3, y - 3), (x + w + 3, y - 3), (x + w + 3, y + h + 3), (x - 3, y + h + 3)],
            1, 'Black', 'rgb(245, 235, 200)',
        )
        # Glass
        canvas.draw_polygon(
            [(x, y), (x + w, y), (x + w, y + h), (x, y + h)],
            1, 'Black', 'rgb(140, 205, 235)',
        )
        # Muntins
        canvas.draw_line((x + w / 2, y), (x + w / 2, y + h), 2, 'rgb(60, 40, 25)')
        canvas.draw_line((x, y + h / 2), (x + w, y + h / 2), 2, 'rgb(60, 40, 25)')
        # Reflection highlight
        canvas.draw_line((x + 4, y + 4), (x + 10, y + 4), 2, 'White')
        canvas.draw_line((x + 4, y + 4), (x + 4, y + 10), 2, 'White')

    draw_window(175, 385)
    draw_window(280, 385)

    # Window on the 3D right side face (parallelogram following the perspective)
    wx, wy = 365, 385
    ww, wh = 22, 28
    # Skew per full depth: matches isometric vector ratio
    skew = (dy / dx) * ww  # how much y changes across the window width
    win_pts = [
        (wx, wy),
        (wx + ww, wy + skew),
        (wx + ww, wy + wh + skew),
        (wx, wy + wh),
    ]
    canvas.draw_polygon(win_pts, 2, 'Black', 'rgb(140, 205, 235)')
    canvas.draw_line((wx + ww / 2, wy + skew / 2), (wx + ww / 2, wy + wh + skew / 2), 2, 'rgb(60, 40, 25)')
    canvas.draw_line((wx, wy + wh / 2), (wx + ww, wy + wh / 2 + skew), 2, 'rgb(60, 40, 25)')

    # Trees
    def draw_tree(tx, ty, scale=1.0):
        tw = 14 * scale
        th = 55 * scale
        # Trunk
        canvas.draw_polygon(
            [(tx - tw / 2, ty), (tx + tw / 2, ty), (tx + tw / 2, ty + th), (tx - tw / 2, ty + th)],
            1, 'rgb(50, 30, 10)', 'rgb(95, 60, 30)',
        )
        # Trunk shading
        canvas.draw_line((tx + tw / 4, ty), (tx + tw / 4, ty + th), 2, 'rgb(70, 45, 20)')
        # Foliage (overlapping circles)
        canvas.draw_circle((tx, ty - 12 * scale), 28 * scale, 1, 'rgb(25, 80, 35)', 'rgb(55, 140, 60)')
        canvas.draw_circle((tx - 20 * scale, ty), 24 * scale, 1, 'rgb(25, 80, 35)', 'rgb(65, 150, 70)')
        canvas.draw_circle((tx + 20 * scale, ty), 24 * scale, 1, 'rgb(25, 80, 35)', 'rgb(65, 150, 70)')
        canvas.draw_circle((tx, ty + 6 * scale), 26 * scale, 1, 'rgb(25, 80, 35)', 'rgb(75, 160, 80)')
        # Highlight
        canvas.draw_circle((tx - 8 * scale, ty - 15 * scale), 8 * scale, 1,
                           'rgb(120, 200, 100)', 'rgb(140, 210, 120)')

    draw_tree(65, 430, 1.3)
    draw_tree(545, 450, 1.0)
    draw_tree(485, 475, 0.7)

    # Little bush
    canvas.draw_circle((140, 510), 18, 1, 'rgb(25, 80, 35)', 'rgb(70, 155, 75)')
    canvas.draw_circle((158, 515), 14, 1, 'rgb(25, 80, 35)', 'rgb(80, 165, 85)')

    # Flowers scattered on the lawn
    def draw_flower(fx, fy, petal_color):
        canvas.draw_circle((fx, fy), 3, 1, petal_color, petal_color)
        canvas.draw_circle((fx + 4, fy), 3, 1, petal_color, petal_color)
        canvas.draw_circle((fx - 4, fy), 3, 1, petal_color, petal_color)
        canvas.draw_circle((fx, fy - 4), 3, 1, petal_color, petal_color)
        canvas.draw_circle((fx, fy + 4), 3, 1, petal_color, petal_color)
        canvas.draw_circle((fx, fy), 2, 1, 'Gold', 'Yellow')

    draw_flower(110, 535, 'Red')
    draw_flower(400, 540, 'Magenta')
    draw_flower(450, 560, 'Red')
    draw_flower(90, 570, 'Magenta')
    draw_flower(420, 580, 'White')
    draw_flower(510, 540, 'White')
    draw_flower(170, 560, 'Red')

    # A couple of birds flying near the sun
    def draw_bird(bx, by):
        canvas.draw_line((bx - 8, by), (bx, by - 5), 2, 'Black')
        canvas.draw_line((bx, by - 5), (bx + 8, by), 2, 'Black')
        canvas.draw_line((bx + 8, by), (bx + 16, by - 5), 2, 'Black')

    draw_bird(380, 140)
    draw_bird(420, 170)


frame = simplegui.create_frame('Testing', 600, 600)
frame.set_canvas_background("Black")
frame.set_draw_handler(draw_handler)
frame.start()
