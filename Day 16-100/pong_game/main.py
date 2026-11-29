from turtle import Screen
import time

from ball import Ball
from paddle import Paddle
from scoreboard import Scoreboard
from divider import Divider

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong game")
screen.tracer(0)

divider = Divider()
scoreboard = Scoreboard()
r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))
ball = Ball()


screen.listen()
screen.onkeypress(r_paddle.start_up, "Up")
screen.onkeyrelease(r_paddle.stop_up, "Up")
screen.onkeypress(r_paddle.start_down, "Down")
screen.onkeyrelease(r_paddle.stop_down, "Down")

screen.onkeypress(l_paddle.start_up, "w")
screen.onkeyrelease(l_paddle.stop_up, "w")
screen.onkeypress(l_paddle.start_down, "s")
screen.onkeyrelease(l_paddle.stop_down, "s")

game_is_on = True
while game_is_on:
    r_paddle.move()
    l_paddle.move()
    ball.move()

    # top/bottom walls (screen edge is ±300, ball radius ~7.5)
    if ball.ycor() > 290 or ball.ycor() < -290:
        ball.bounce_y()

    # paddles: close to the paddle AND at the paddle's x position
    if (ball.distance(r_paddle) < 50 and ball.xcor() > 330 and ball.x_move > 0) or \
            (ball.distance(l_paddle) < 50 and ball.xcor() < -330 and ball.x_move < 0):
        ball.bounce_x()

    # missed: went past a paddle
    # ball went past the RIGHT paddle → left player scores
    if ball.xcor() > 390:
        ball.reset_position()
        scoreboard.l_point()

    # ball went past the LEFT paddle → right player scores
    if ball.xcor() < -390:
        ball.reset_position()
        scoreboard.r_point()

    screen.update()
    time.sleep(1 / 60)   # ~60 fps

screen.exitonclick()