import turtle

# Set up the screen and turtle
screen = turtle.Screen()
t = turtle.Turtle()
t.speed(3)  # Set drawing speed (1 = slow, 10 = fast)

# 1. Draw an Equilateral Triangle
t.penup()
t.goto(-150, 0)  # Move to the left side without drawing
t.pendown()

for _ in range(3):
    t.forward(100)  # Move forward by 100 units
    t.left(120)     # Turn left by 120 degrees

# 2. Draw a Rectangle
t.penup()
t.goto(50, 0)    # Move to the right side without drawing
t.pendown()

for _ in range(2):
    t.forward(140)  # Draw the length
    t.left(90)      # Turn 90 degrees
    t.forward(80)   # Draw the width
    t.left(90)      # Turn 90 degrees

# Keep the window open until clicked
screen.exitonclick()
