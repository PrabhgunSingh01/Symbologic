import turtle
import sys
import random
import math

# --- Configuration & Levels ---
TILE_SIZE = 30
# 5 Levels: Balanced for a moderate challenge
LEVELS = [
    # Level 1: The Basics (Warm up)
    ["WWWWWWWW", 
     "W P    W", 
     "W  B   W", 
     "W    G W", 
     "WWWWWWWW"],
    
    # Level 2: The Corridor (Must push box past a wall to reach the goal)
    ["WWWWWWWWWW",
     "W P      W",
     "W WWWBWW W",
     "W      G W",
     "WWWWWWWWWW"],
    
    # Level 3: The Switch (Two boxes, limited space to get behind them)
    ["WWWWWWWWWW",
     "W G    G W",
     "W  W  W  W",
     "W  B  B  W",
     "W   P    W",
     "W        W",
     "WWWWWWWWWW"],
    
    # Level 4: The Tetris (Narrow paths requiring a specific order)
    ["WWWWWWWWWW",
     "W P      W",
     "W  WWB   W",
     "W  G B   W",
     "W  WWG   W",
     "W        W",
     "WWWWWWWWWW"],
    
    # Level 5: The Starship Core (Three boxes, tight maneuvering)
    ["WWWWWWWWWWW",
     "W G  G  G W",
     "W WW  WW  W",
     "W  B  B B W",
     "W    P    W",
     "W         W",
     "WWWWWWWWWWW"]
]

# --- Setup ---
screen = turtle.Screen()
screen.bgcolor("#0a0a1a")
screen.setup(800, 800)
screen.tracer(0)

current_level_idx = 0
walls, boxes, goals = [], [], []

player = turtle.Turtle("circle")
player.color("#00ff88")
player.penup()

ui_pen = turtle.Turtle()
ui_pen.hideturtle()
ui_pen.speed(0)
ui_pen.penup()

# --- Aesthetic & UI ---

def draw_starfield():
    star_pen = turtle.Turtle()
    star_pen.hideturtle()
    star_pen.speed(0)
    star_pen.penup()
    star_pen.color("white")
    for _ in range(80):
        x = random.randint(-380, 380)
        y = random.randint(-380, 380)
        star_pen.goto(x, y)
        star_pen.dot(random.randint(1, 3))

def draw_level_icon(x, y):
    ui_pen.color("#00ccff")
    ui_pen.goto(x, y); ui_pen.setheading(45); ui_pen.pendown()
    for _ in range(4): ui_pen.forward(15); ui_pen.left(90)
    ui_pen.penup(); ui_pen.goto(x, y + 10); ui_pen.dot(5)

def draw_ui():
    ui_pen.clear()
    ui_pen.width(2)
    draw_level_icon(-315, 315)
    ui_pen.color("#ffd700")
    start_x, start_y = -320, 310
    for i in range(current_level_idx + 1):
        ui_pen.goto(start_x + (i * 12), start_y); ui_pen.pendown()
        ui_pen.goto(start_x + (i * 12), start_y - 20); ui_pen.penup()
    ui_pen.color("#3399ff")
    ui_pen.goto(240, 310); ui_pen.write("R", font=("Arial", 18, "bold"))
    ui_pen.goto(280, 320); ui_pen.pendown()
    for i in range(12): ui_pen.forward(i * 1.5); ui_pen.left(45)
    ui_pen.penup()

def draw_trophy():
    ui_pen.clear(); ui_pen.color("#ffd700"); ui_pen.width(6)
    ui_pen.goto(-60, 60); ui_pen.begin_fill(); ui_pen.setheading(0)
    for _ in range(2): ui_pen.forward(120); ui_pen.right(90); ui_pen.forward(90); ui_pen.right(90)
    ui_pen.end_fill()
    ui_pen.goto(-15, -30); ui_pen.begin_fill()
    for _ in range(2): ui_pen.forward(30); ui_pen.right(90); ui_pen.forward(50); ui_pen.right(90)
    ui_pen.end_fill()
    ui_pen.goto(-80, -80); ui_pen.begin_fill()
    for _ in range(2): ui_pen.forward(160); ui_pen.right(90); ui_pen.forward(25); ui_pen.right(90)
    ui_pen.end_fill()
    ui_pen.penup(); ui_pen.goto(-60, 45); ui_pen.pendown(); ui_pen.circle(35, -180)
    ui_pen.penup(); ui_pen.goto(60, 45); ui_pen.setheading(0); ui_pen.pendown(); ui_pen.circle(35, 180)
    ui_pen.penup(); ui_pen.color("#ff3333"); ui_pen.goto(180, -320)
    ui_pen.write("ENTER", font=("Courier", 18, "bold"))
    ui_pen.goto(250, -310); ui_pen.pendown(); ui_pen.setheading(0)
    for _ in range(4): ui_pen.forward(40); ui_pen.left(90)
    ui_pen.penup(); ui_pen.goto(260, -290); ui_pen.pendown(); ui_pen.forward(20)
    ui_pen.left(135); ui_pen.forward(10); ui_pen.backward(10); ui_pen.left(90); ui_pen.forward(10)
    screen.update()

# --- Logic ---

def get_screen_coords(x, y, layout):
    ox = -(len(layout[0]) * TILE_SIZE) / 2
    oy = (len(layout) * TILE_SIZE) / 2
    return ox + (x * TILE_SIZE), oy - (y * TILE_SIZE)

def clear_level():
    for obj in walls + boxes + goals:
        obj.hideturtle()
        obj.goto(3000, 3000)
    walls.clear(); boxes.clear(); goals.clear()

def load_level(idx):
    global current_level_idx
    clear_level()
    if idx >= len(LEVELS):
        player.hideturtle(); draw_trophy(); return
    draw_ui()
    layout = LEVELS[idx]
    for y, row in enumerate(layout):
        for x, char in enumerate(row):
            sx, sy = get_screen_coords(x, y, layout)
            if char == "W":
                w = turtle.Turtle("square"); w.color("#ff3333"); w.penup(); w.goto(sx, sy); walls.append(w)
            elif char == "G":
                g = turtle.Turtle("circle"); g.color("#ffd700"); g.shapesize(0.4); g.penup(); g.goto(sx, sy); goals.append(g)
            elif char == "B":
                b = turtle.Turtle("square"); b.color("#3399ff"); b.penup(); b.goto(sx, sy); boxes.append(b)
            elif char == "P":
                player.goto(sx, sy)
    screen.update()

def move_player(dx, dy):
    if current_level_idx >= len(LEVELS): return
    next_x, next_y = player.xcor() + dx, player.ycor() + dy
    if any(w.distance(next_x, next_y) < 5 for w in walls): return
    target_box = next((b for b in boxes if b.distance(next_x, next_y) < 5), None)
    if target_box:
        bx, by = target_box.xcor() + dx, target_box.ycor() + dy
        if any(w.distance(bx, by) < 5 for w in walls) or any(b.distance(bx, by) < 5 for b in boxes): return
        target_box.goto(bx, by)
    player.goto(next_x, next_y)
    check_win()

def check_win():
    global current_level_idx
    if all(any(b.distance(g) < 5 for b in boxes) for g in goals) and goals:
        current_level_idx += 1
        load_level(current_level_idx)

def close_game():
    if current_level_idx >= len(LEVELS): screen.bye(); sys.exit()

# Controls
screen.listen()
screen.onkey(lambda: move_player(0, TILE_SIZE), "Up")
screen.onkey(lambda: move_player(0, -TILE_SIZE), "Down")
screen.onkey(lambda: move_player(-TILE_SIZE, 0), "Left")
screen.onkey(lambda: move_player(TILE_SIZE, 0), "Right")
screen.onkey(lambda: load_level(current_level_idx), "r")
screen.onkey(close_game, "Return")

draw_starfield()
load_level(current_level_idx)

counter = 0
while True:
    counter += 0.05
    if current_level_idx < len(LEVELS):
        pulse = 0.4 + (math.sin(counter) * 0.05)
        for g in goals: g.shapesize(pulse)
    screen.update()