import turtle as trtl
import random
import math

trtl.speed(0)
trtl.hideturtle()
trtl.Screen()._root.lift()
trtl.Screen()._root.focus_force()

trtl.color("red")
trtl.pensize(10)

for i in range(3):
    trtl.penup()
    trtl.goto((random.random()-.5)*500,(random.random()-.5)*500)
    trtl.pendown()
    for i in range(21):
        trtl.color("red")
        if (math.floor(i/3))%3==1:
            trtl.color("orange")
        elif (math.floor(i/3))%3==2:
            trtl.color("yellow")
        trtl.setx(trtl.xcor()-40)
        trtl.forward(40)
        trtl.penup()
        trtl.sety(trtl.ycor()+10)
        trtl.pendown()


trtl.done()
