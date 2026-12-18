import turtle

t = turtle.Turtle()
t.speed(3)

t.color("blue")
t.begin_fill()
for i in range(4):
    t.forward(50)
    t.left(90)
t.end_fill()

t.penup()
t.goto(50, 0)
t.pendown()

t.color("yellow")
t.begin_fill()
for i in range(4):
    t.forward(50)
    t.left(90)
t.end_fill()

t.penup()
t.goto(0, 50)
t.pendown()

t.color("red")
t.begin_fill()
for i in range(4):
    t.forward(50)
    t.left(90)
t.end_fill()

t.penup()
t.goto(50, 50)
t.pendown()

t.color("green")
t.begin_fill()
for i in range(4):
    t.forward(50)
    t.left(90)
t.end_fill()

turtle.done()
