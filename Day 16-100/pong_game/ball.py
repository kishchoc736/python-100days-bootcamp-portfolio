from turtle import Turtle

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.shapesize(stretch_wid=0.75, stretch_len=0.75)
        self.color("yellow")
        self.goto(0, 0)
        self.x_move = 5  # pixels per frame, sideways
        self.y_move = 5

    def move(self):
        self.goto(self.xcor() + self.x_move, self.ycor() + self.y_move)

    def bounce_y(self):  # hit top/bottom wall
        self.y_move *= -1

    def bounce_x(self):  # hit a paddle
        self.x_move *= -1

    def reset_position(self):
        self.goto(0, 0)
        self.bounce_x()  # serve toward the player who just scored

