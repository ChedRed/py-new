import turtle as trtl

trtl.speed(0)
trtl.hideturtle()
trtl.Screen()._root.lift()
trtl.Screen()._root.focus_force()

# original flower program

trtl.color("green")
trtl.pensize(15)
trtl.goto(0, -150)
trtl.setheading(90)
trtl.forward(300)
trtl.backward(200)

trtl.setheading(270)
trtl.circle(20, 120, 20)
trtl.setheading(90)
trtl.goto(0, -60)

trtl.forward(60)
trtl.setheading(0)

trtl.penup()
trtl.shape("circle")
trtl.turtlesize(2)

trtl.color("darkorchid")
trtl.goto(-30,350)

# My part

for petal in range(9):
    trtl.turtlesize(3)
    trtl.forward(60)
    trtl.right(40)
    trtl.stamp()

trtl.goto(-150,100)
trtl.color("blue")

for petal in range(9):
    trtl.turtlesize(3)
    trtl.forward(60)
    trtl.right(40)
    trtl.stamp()

trtl.goto(90,150)
trtl.color("red")

for petal in range(9):
    trtl.turtlesize(3)
    trtl.forward(60)
    trtl.right(40)
    trtl.stamp()

trtl.done()
