import os
os.environ["TK_SILENCE_DEPRECATION"] = "1"

import colorsys
import turtle

# Create the screen and set its size explicitly
screen = turtle.Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")

t = turtle.Turtle()
t.speed(0)
t.width(1)
t.hideturtle()

n, h = 36, 0
for i in range(200):
    c = colorsys.hsv_to_rgb(h, 1, 1)
    t.color(c)
    h += 1 / n
    t.forward(i)
    t.left(135)
    t.forward(i)
    t.left(50)
    t.circle(i, 45)
turtle.done()
