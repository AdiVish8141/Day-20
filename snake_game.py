import time
from turtle import Turtle
STARTING_POSITION = [(0, 0), (-20, 0), (-40, 0)]
DISTANCE = 20
UP = 90
DOWN =270
RIGHT = 0
LEFT = 180

#this is the class
class Snake:
    def __init__(self):
        self.segment = []
        self.create_snake()
        self.head = self.segment[0]
        self.move()
        self.move_right()
        self.move_left()
        self.move_up()
        self.move_down()
# this is for the snake
    def create_snake(self):
        for positions in STARTING_POSITION:
            self.add_segment(positions)

    def move(self):
        for seg_num in range(len(self.segment) - 1, 0, -1):
            new_x = self.segment[seg_num - 1].xcor()
            new_y = self.segment[seg_num - 1].ycor()
            self.segment[seg_num].goto(new_x, new_y)
        time.sleep(0.1)
        self.segment[0].fd(DISTANCE)
    def reset(self):
        for seg in self.segment:
            seg.goto(1000,1000)
        self.segment.clear()
        self.create_snake()
        self.head = self.segment[0]

    def add_segment(self,position):
        new_segment = Turtle("square")
        new_segment.color("blue")
        new_segment.penup()
        new_segment.goto(position)
        self.segment.append(new_segment)


    def extend(self):
        self.add_segment(self.segment[-1].position())

    def move_right(self):
        if self.head.heading() != LEFT:
            return self.head.setheading(RIGHT)
    def move_left(self):
        if self.head.heading() != RIGHT :
            return self.head.setheading(LEFT)
    def move_up(self):
        if self.head.heading() != DOWN:
            return self.head.setheading(UP)
    def move_down(self):
        if self.head.heading() != UP:
            return self.head.setheading(DOWN)