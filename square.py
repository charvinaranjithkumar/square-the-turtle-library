import turtle
screen = turtle.Screen()
screen.bgcolor("black")      
screen.title("Square Drawing with Turtle")

pen = turtle.Turtle()
pen.color("white")           
pen.pensize(5)               

for _ in range(4):
    pen.forward(100)
    pen.right(90)
pen.hideturtle()

turtle.done()
