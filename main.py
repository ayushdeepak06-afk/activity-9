import turtle
turtle.Screen().bgcolor("orange")
turtle.Screen().title("square")
my_pen=turtle.Turtle()
side_length = 100

for _ in range(4):
    my_pen.forward(side_length)
    my_pen.left(90)
turtle.exitonclick()
