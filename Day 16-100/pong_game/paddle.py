from turtle import Turtle

SPEED = 10       # pixels per frame
LIMIT = 250      # keeps the paddle on screen (300 - half paddle height)

class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.shape("square")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.color("white")
        self.penup()
        self.goto(position)
        self.moving_up = False
        self.moving_down = False

    # key handlers just flip flags
    def start_up(self):   self.moving_up = True
    def stop_up(self):    self.moving_up = False
    def start_down(self): self.moving_down = True
    def stop_down(self):  self.moving_down = False

    # called every frame
    def move(self):
        y = self.ycor()
        if self.moving_up and y < LIMIT:
            y += SPEED
        if self.moving_down and y > -LIMIT:
            y -= SPEED
        self.goto(self.xcor(), y)