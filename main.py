import turtle
import random

# Setup screen - Merry Christmas!
screen = turtle.Screen()
screen.bgcolor("#0d1b2a")
screen.setup(width=800, height=900)
screen.title("Merry Christmas Tree 2025!")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

def draw_triangle(x, y, width, height, color):
    """Draw filled triangle for tree layers - Merry Christmas!"""
    t.penup()
    t.goto(x - width/2, y)
    t.pendown()
    t.fillcolor(color)
    t.pencolor(color)
    t.begin_fill()
    t.goto(x, y + height)
    t.goto(x + width/2, y)
    t.goto(x - width/2, y)
    t.end_fill()

def draw_circle(x, y, radius, color):
    """Draw ornament circle - Merry Christmas ornament!"""
    t.penup()
    t.goto(x, y - radius)
    t.pendown()
    t.fillcolor(color)
    t.pencolor(color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

def draw_star(x, y, size, color):
    """Draw star on top - Merry Christmas star!"""
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.fillcolor(color)
    t.pencolor(color)
    t.begin_fill()
    for _ in range(5):
        t.forward(size)
        t.right(144)
    t.end_fill()

def draw_tree_trunk():
    """Draw tree trunk - Merry Christmas trunk!"""
    t.penup()
    t.goto(-30, -300)
    t.pendown()
    t.fillcolor("#654321")
    t.pencolor("#654321")
    t.begin_fill()
    t.goto(30, -300)
    t.goto(30, -200)
    t.goto(-30, -200)
    t.goto(-30, -300)
    t.end_fill()

def draw_tree_layers():
    """Draw green tree layers - Merry Christmas layers!"""
    # Tree colors - gradient from dark to light green
    colors = ["#0d5c3a", "#0e7c4d", "#0f9d58"]
    
    # Bottom layer - widest
    draw_triangle(0, -200, 400, 150, colors[0])
    
    # Middle-bottom layer
    draw_triangle(0, -100, 350, 140, colors[1])
    
    # Middle layer
    draw_triangle(0, 0, 300, 130, colors[0])
    
    # Middle-top layer
    draw_triangle(0, 90, 250, 120, colors[2])
    
    # Top layer
    draw_triangle(0, 170, 200, 110, colors[1])
    
    # Very top layer
    draw_triangle(0, 240, 150, 90, colors[0])

def draw_ornaments():
    """Draw colorful ornaments - Merry Christmas ornaments!"""
    ornament_colors = ["#ff0000", "#ffd700", "#0080ff", "#ff69b4", 
                       "#ff4500", "#9370db", "#00ced1", "#ff1493"]
    
    # Ornament positions across tree layers
    positions = [
        # Bottom layer
        (-150, -180), (-100, -150), (-50, -170), (50, -160), (100, -145), (150, -175),
        # Middle-bottom layer
        (-130, -80), (-80, -60), (-30, -75), (30, -70), (80, -55), (130, -85),
        # Middle layer
        (-110, 20), (-60, 35), (-20, 15), (20, 25), (60, 40), (110, 18),
        # Middle-top layer
        (-90, 110), (-50, 125), (0, 115), (50, 130), (90, 108),
        # Top layer
        (-70, 190), (-30, 205), (0, 195), (30, 210), (70, 188),
        # Very top
        (-40, 260), (0, 270), (40, 258)
    ]
    
    for x, y in positions:
        color = random.choice(ornament_colors)
        draw_circle(x, y, 8, color)
        # Add shine to ornament - Merry Christmas shine!
        draw_circle(x - 3, y + 3, 3, "white")

def draw_lights():
    """Draw twinkling lights - Merry Christmas lights!"""
    light_colors = ["#ffff00", "#ffffff", "#ffe135"]
    
    # Light positions on tree
    light_positions = [
        (-180, -160), (-120, -190), (-70, -130), (0, -180), (70, -140), (120, -185), (180, -155),
        (-140, -40), (-90, -90), (-40, -50), (40, -60), (90, -85), (140, -45),
        (-100, 50), (-50, 10), (0, 40), (50, 15), (100, 45),
        (-80, 140), (-40, 100), (0, 135), (40, 105), (80, 138),
        (-60, 220), (-20, 180), (20, 225), (60, 215),
        (-30, 280), (30, 275)
    ]
    
    for x, y in light_positions:
        color = random.choice(light_colors)
        draw_circle(x, y, 5, color)

def draw_garland():
    """Draw garland strings - Merry Christmas garland!"""
    # Garland removed for cleaner look
    pass

def draw_star_topper():
    """Draw star on top of tree - Merry Christmas star topper!"""
    # Large golden star
    draw_star(0, 320, 40, "#ffd700")
    
    # Inner bright star for glow effect
    draw_star(0, 320, 25, "#ffff00")
    
    # Center white shine
    draw_circle(0, 325, 8, "white")

def draw_presents():
    """Draw presents under tree - Merry Christmas presents!"""
    present_data = [
        # (x, y, width, height, color, ribbon_color)
        (-120, -300, 50, 40, "#ff0000", "#ffd700"),
        (-60, -300, 45, 50, "#0080ff", "#ff69b4"),
        (20, -300, 55, 45, "#9370db", "#00ced1"),
        (90, -300, 48, 38, "#ff1493", "#32cd32")
    ]
    
    for x, y, w, h, box_color, ribbon_color in present_data:
        # Draw box
        t.penup()
        t.goto(x, y)
        t.pendown()
        t.fillcolor(box_color)
        t.pencolor(box_color)
        t.begin_fill()
        for _ in range(2):
            t.forward(w)
            t.left(90)
            t.forward(h)
            t.left(90)
        t.end_fill()
        
        # Draw ribbon - horizontal
        t.penup()
        t.goto(x, y + h/2 - 3)
        t.pendown()
        t.fillcolor(ribbon_color)
        t.pencolor(ribbon_color)
        t.begin_fill()
        t.forward(w)
        t.left(90)
        t.forward(6)
        t.left(90)
        t.forward(w)
        t.left(90)
        t.forward(6)
        t.end_fill()
        
        # Draw ribbon - vertical
        t.penup()
        t.goto(x + w/2 - 3, y)
        t.pendown()
        t.begin_fill()
        t.forward(6)
        t.left(90)
        t.forward(h)
        t.left(90)
        t.forward(6)
        t.left(90)
        t.forward(h)
        t.end_fill()
        
        # Draw bow on top
        draw_circle(x + w/2, y + h + 5, 6, ribbon_color)
        draw_circle(x + w/2 - 8, y + h + 8, 5, ribbon_color)
        draw_circle(x + w/2 + 8, y + h + 8, 5, ribbon_color)

def draw_snowflakes():
    """Draw falling snowflakes - Merry Christmas snowflakes!"""
    t.pensize(2)
    t.pencolor("white")
    
    # Random snowflake positions
    for _ in range(25):
        x = random.randint(-380, 380)
        y = random.randint(-350, 400)
        size = random.randint(6, 12)
        
        t.penup()
        t.goto(x, y)
        
        # Draw 6-pointed snowflake
        for angle in range(0, 360, 60):
            t.setheading(angle)
            t.pendown()
            t.forward(size)
            t.backward(size)
            t.penup()

def draw_message():
    """Write Merry Christmas message - Merry Christmas 2025!"""
    t.penup()
    t.goto(0, -380)
    t.pencolor("#ffd700")
    style = ("Arial", 28, "bold")
    t.write("Merry Christmas 2025!", font=style, align="center")

def draw_santa():
    """Draw cute Santa next to tree - Merry Christmas Santa!"""
    santa_x = 280
    santa_y = -100
    
    # Body - Merry Christmas body!
    draw_circle(santa_x, santa_y, 45, "#dc2626")
    
    # Face - Merry Christmas face!
    draw_circle(santa_x, santa_y + 60, 35, "#ffd4a3")
    
    # Eyes - Merry Christmas eyes!
    draw_circle(santa_x - 12, santa_y + 68, 6, "white")
    draw_circle(santa_x + 12, santa_y + 68, 6, "white")
    draw_circle(santa_x - 12, santa_y + 68, 4, "#2d3748")
    draw_circle(santa_x + 12, santa_y + 68, 4, "#2d3748")
    draw_circle(santa_x - 10, santa_y + 70, 2, "white")
    draw_circle(santa_x + 14, santa_y + 70, 2, "white")
    
    # Nose - Merry Christmas nose!
    draw_circle(santa_x, santa_y + 60, 6, "#ff6b6b")
    
    # Cheeks - Merry Christmas rosy cheeks!
    draw_circle(santa_x - 25, santa_y + 55, 8, "#ffb3ba")
    draw_circle(santa_x + 25, santa_y + 55, 8, "#ffb3ba")
    
    # Smile - Merry Christmas smile!
    t.penup()
    t.goto(santa_x - 15, santa_y + 50)
    t.setheading(-60)
    t.pendown()
    t.pencolor("#2d3748")
    t.pensize(2)
    t.circle(15, 120)
    
    # Beard - Merry Christmas beard!
    t.penup()
    t.goto(santa_x - 30, santa_y + 45)
    t.pendown()
    t.fillcolor("white")
    t.pencolor("white")
    t.pensize(1)
    t.begin_fill()
    t.goto(santa_x - 32, santa_y + 30)
    t.goto(santa_x - 25, santa_y + 15)
    t.goto(santa_x, santa_y + 10)
    t.goto(santa_x + 25, santa_y + 15)
    t.goto(santa_x + 32, santa_y + 30)
    t.goto(santa_x + 30, santa_y + 45)
    t.goto(santa_x - 30, santa_y + 45)
    t.end_fill()
    
    # Beard puffs - Merry Christmas puffs!
    draw_circle(santa_x - 20, santa_y + 25, 6, "white")
    draw_circle(santa_x, santa_y + 20, 6, "white")
    draw_circle(santa_x + 20, santa_y + 25, 6, "white")
    
    # Hat - Merry Christmas hat!
    t.penup()
    t.goto(santa_x - 35, santa_y + 85)
    t.pendown()
    t.fillcolor("#dc2626")
    t.pencolor("#dc2626")
    t.begin_fill()
    t.goto(santa_x - 20, santa_y + 105)
    t.goto(santa_x - 10, santa_y + 110)
    t.goto(santa_x, santa_y + 112)
    t.goto(santa_x + 10, santa_y + 110)
    t.goto(santa_x + 20, santa_y + 105)
    t.goto(santa_x + 35, santa_y + 85)
    t.goto(santa_x - 35, santa_y + 85)
    t.end_fill()
    
    # Hat trim - Merry Christmas trim!
    t.penup()
    t.goto(santa_x - 40, santa_y + 85)
    t.pendown()
    t.fillcolor("white")
    t.pencolor("white")
    t.begin_fill()
    for i in range(4):
        t.circle(5, 180)
        t.left(180)
    t.end_fill()
    
    # Hat pompom - Merry Christmas pompom!
    draw_circle(santa_x, santa_y + 112, 8, "white")
    
    # Belt - Merry Christmas belt!
    t.penup()
    t.goto(santa_x - 45, santa_y - 5)
    t.pendown()
    t.fillcolor("#1a1a1a")
    t.pencolor("#1a1a1a")
    t.begin_fill()
    t.goto(santa_x + 45, santa_y - 5)
    t.goto(santa_x + 45, santa_y - 15)
    t.goto(santa_x - 45, santa_y - 15)
    t.end_fill()
    
    # Belt buckle - Merry Christmas buckle!
    draw_circle(santa_x, santa_y - 10, 10, "#ffd700")
    draw_circle(santa_x, santa_y - 10, 7, "#1a1a1a")
    
    # Arms - Merry Christmas arms!
    t.penup()
    t.goto(santa_x - 35, santa_y + 10)
    t.pendown()
    t.fillcolor("#dc2626")
    t.pencolor("#dc2626")
    t.begin_fill()
    t.goto(santa_x - 60, santa_y - 10)
    t.goto(santa_x - 55, santa_y - 5)
    t.goto(santa_x - 30, santa_y + 15)
    t.end_fill()
    draw_circle(santa_x - 58, santa_y - 8, 10, "white")
    
    t.penup()
    t.goto(santa_x + 35, santa_y + 10)
    t.pendown()
    t.fillcolor("#dc2626")
    t.begin_fill()
    t.goto(santa_x + 60, santa_y - 10)
    t.goto(santa_x + 55, santa_y - 5)
    t.goto(santa_x + 30, santa_y + 15)
    t.end_fill()
    draw_circle(santa_x + 58, santa_y - 8, 10, "white")
    
    # Legs - Merry Christmas legs!
    t.penup()
    t.goto(santa_x - 18, santa_y - 45)
    t.pendown()
    t.fillcolor("#dc2626")
    t.begin_fill()
    t.goto(santa_x - 22, santa_y - 70)
    t.goto(santa_x - 10, santa_y - 70)
    t.goto(santa_x - 8, santa_y - 45)
    t.end_fill()
    draw_circle(santa_x - 16, santa_y - 80, 10, "#1a1a1a")
    
    t.penup()
    t.goto(santa_x + 8, santa_y - 45)
    t.pendown()
    t.fillcolor("#dc2626")
    t.begin_fill()
    t.goto(santa_x + 10, santa_y - 70)
    t.goto(santa_x + 22, santa_y - 70)
    t.goto(santa_x + 18, santa_y - 45)
    t.end_fill()
    draw_circle(santa_x + 16, santa_y - 80, 10, "#1a1a1a")

# Draw complete Christmas tree scene - Merry Christmas!
draw_snowflakes()
draw_tree_trunk()
draw_tree_layers()
draw_garland()
draw_ornaments()
draw_lights()
draw_star_topper()
draw_presents()
draw_santa()
draw_message()

# Keep window open - Merry Christmas!
turtle.done()