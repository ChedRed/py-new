#   a117_traversing_turtles.py
#   Add code to make turtles move in a circle and change colors.
import turtle as trtl

# create an empty list of turtles
my_turtles = []

# use interesting shapes and colors
turtle_shapes = ["arrow", "turtle", "circle", "square", "triangle", "classic", "arrow"]
turtle_colors = ["red", "blue", "green", "orange", "purple", "gold", "blue"]
direction = 90

for s in turtle_shapes:
  t = trtl.Turtle(shape=s)
  t.color(turtle_colors[len(turtle_colors)-1])
  turtle_colors.pop()
  t.penup()
  my_turtles.append(t)

# Setup start variables
count = 0
startx = 0
starty = 0

# Move each turtle from startx
for t in my_turtles:
  t.left(direction)
  t.goto(startx, starty)
  t.pendown()
  t.right(45)
  t.forward(count*10+50)

# Modify start variables
  startx = t.xcor()
  starty = t.ycor()
  direction -= 45
  count += 1

trtl.done()
