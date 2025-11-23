#   a114_nested_loops_3.py
import turtle as trtl

color1 = "orange"
color2 = "purple"

wn = trtl.Screen()
width = 500
height = 500

painter = trtl.Turtle()
painter.speed(0)
painter.color(color1)

answer = "y"
while (answer == "y"):
  wn.clearscreen()
  painter.goto(0,0)
  space = 0

  angle = int(input("angle:"))
  seg = int(360/angle)
  while painter.ycor() < height:
    if int(space/10)%2==0:
        painter.fillcolor(color1)
        painter.color(color1)
    else:
        painter.fillcolor(color2)
        painter.color(color2)
    painter.right(angle)
    painter.forward(2 * space + 10) # experiment
    painter.begin_fill()
    painter.circle(3)
    painter.end_fill()
    space += .1
  answer = input("again?")

wn.bye()
