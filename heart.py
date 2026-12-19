import math  
from turtle import *  

def hearts(k):
    return 15 * math.sin(k)**5

def heartb(k):
    return 15 * math.cos(k)-5 * math.cos(2*k)-2 * math.cos(3*k) - math.cos(4*k)

# set up the turtle
speed(0)
bgcolor("black")
penup()
color('red') 

penup()
color("red")
for angle in range(0, 360, 1):
    rad = math.radians(angle)
    x_start = hearts(rad)*20
    y_start = heartb(rad)*20
    goto(0,0)
    pendown()
    goto(x_start, y_start)
    penup()
    
penup()
goto(0, -20)
color("white")
write("!!! Hi !!!", align="center", font=("Arial", 20, "bold"))

done()