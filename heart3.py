import math
from turtle import *

def hearta(k):
    return 15 * (math.sin(k) ** 3)

def heartb(k):
    return 12 * math.cos(k) - 5 * math.cos(2 * k) - 2 * math.cos(3 * k) - math.cos(4 * k)

# Setup
speed(0)
bgcolor("#050A30")
color("#FF007F")
hideturtle()

# Draw radial lines
for i in range(0, 360, 2):  # every 2 degrees
    k = math.radians(i)
    x = hearta(k) * 20
    y = heartb(k) * 20
    penup()
    goto(0, 0)
    pendown()
    goto(x, y)

done()