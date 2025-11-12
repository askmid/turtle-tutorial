import turtle 
t = turtle.Turtle()
t.shape('turtle') 
t.speed(1)

t.fillcolor('blue')

t.begin_fill()

t.penup()
t.goto(-400,400)
t.pendown()


t.forward(800)
t.right(90)
t.forward(800)
t.right(90)
t.forward(800)
t.right(90)
t.forward(800)

t.end_fill()






turtle.done()