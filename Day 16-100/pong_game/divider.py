from turtle import Turtle

class Divider(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.color("white")
        self.pensize(3)
        self.penup()
        self.goto(0, 300)       # top centre of the screen
        self.setheading(270)    # face down
        self.draw_dashes()

    def draw_dashes(self):
        while self.ycor() > -300:
            self.pendown()
            self.forward(20)    # draw a dash
            self.penup()
            self.forward(20)    # leave a gap