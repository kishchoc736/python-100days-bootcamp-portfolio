import random
from turtle import Turtle

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10
LANES = list(range(-240, 280, 40))
SPAWN_GAP_X = 240  # a car must have driven left of this x before another can spawn in its lane


class CarManager:
    def __init__(self):
        self.all_cars = []
        self.car_speed = STARTING_MOVE_DISTANCE

    def create_car(self):
        random_chance = random.randint(1, 6)
        if random_chance == 1:
            new_y = random.choice(LANES)

            # Is any car in this lane still too close to the spawn point?
            lane_clear = True
            for car in self.all_cars:
                if abs(car.ycor() - new_y) < 1 and car.xcor() > SPAWN_GAP_X:
                    lane_clear = False

            if lane_clear:
                turtle = Turtle()
                turtle.color(random.choice(COLORS))
                turtle.shape("square")
                turtle.shapesize(stretch_wid=1, stretch_len=2)
                turtle.penup()
                turtle.goto(300, new_y)
                self.all_cars.append(turtle)

    def move_cars(self):
        for car in self.all_cars:
            car.setheading(180)
            car.forward(self.car_speed)

    def level_up(self):
        self.car_speed += MOVE_INCREMENT
