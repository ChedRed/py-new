# Using Zed since Trinket is a nightmare to code on

# Import turtle library
import turtle as trtl

# Create a turtle and hide it
trtl.hideturtle()

# painter = trtl.Turtle() This function creates a duplicate :(

# Force the Turtle screen to the front
trtl.Screen()._root.lift()
trtl.Screen()._root.focus_force()

# Set inital position
trtl.penup()
trtl.goto(-100,-50)
trtl.pendown()

# Draw left tire
trtl.circle(25,360)

# Move to next position
trtl.penup()
trtl.goto(100,-50)
trtl.pendown()

# Draw right tire
trtl.circle(25,360)

# Move to next position
trtl.penup()
trtl.goto(-75,-25)
trtl.pendown()

# Draw underside of car
trtl.goto(75,-25)

# Move to next position
trtl.penup()
trtl.goto(-125,-25)
trtl.pendown()

# Draw back of car
trtl.circle(10,-90)

# Draw exhaust
trtl.goto(-145,-15)
trtl.goto(-145,-5)
trtl.goto(-135,-5)
trtl.goto(-135,-15)

# Draw the rest of the back of the car, plus the spoiler
trtl.goto(-135,70)
trtl.goto(-125,70)
trtl.goto(-130,40)

# Draw the top of the car
trtl.goto(125,40)

# Draw front of the car
trtl.setheading(180)
trtl.circle(10,-90)
trtl.goto(135,-15)

# Draw other front of the car
trtl.setheading(90)
trtl.circle(10,-90)

# Move to final position
trtl.penup()
trtl.goto(-80,40)
trtl.pendown()

# Draw roof! (This is the real nightmare)
trtl.setheading(-120)
trtl.circle(80,-120)

# Check out this neat function!
trtl.done()
