import turtle
import random
s=turtle.Screen()
s.setup(1000,1000)

def foodmove():
    x=random.randint(-500,500)
    y=random.randint(-500,500)
    food.penup()
    food.goto(x,y)

 #varibles   
q=turtle.Turtle()
food=turtle.Turtle()
s=turtle.Screen()

q.direction="stop"

#turtle shape and colours
food.turtlesize(2.5)
q.turtlesize(2.5)
food.shape ("turtle")
q.shape ("square")
q.color ("green")
q.penup()

s.listen()
def tleft ():
    q.direction="left"
s.onkey(tleft,"a")

def tright ():
    q.direction="right"
s.onkey(tright,"d")

def tup ():
    q.direction="up"
s.onkey(tup,"w")

def tdown ():
    q.direction="down"
s.onkey(tdown,"s")

def move ():
    if q.direction=="left":
        xc=q.xcor()
        q.setx(xc-10)

    elif q.direction=="right":
        xc=q.xcor()
        q.setx(xc+10)

    elif q.direction=="up":
        yc=q.ycor()
        q.sety(yc+10)

    elif q.direction=="down":
        yc=q.ycor()
        q.sety(yc-10)

foodmove()

while True:
    move()
