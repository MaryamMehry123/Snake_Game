from turtle import Turtle


STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]

class Snake:
    def __init__(self):
         self.segments = []
         self.create_snake()
         self.head = self.segments[0]


    def create_snake(self):
        for position in STARTING_POSITIONS:
            self.add_segment(position)


    def add_segment(self, position):
        newSnake = Turtle("square")
        newSnake.color("white")
        newSnake.penup()
        newSnake.goto(position)
        self.segments.append(newSnake)

    def reset(self):
        for seg in self.segments:
            seg.goto(1000, 1000)
        self.segments.clear()
        self.create_snake()
        self.head = self.segments[0]


    def extend(self):
        self.add_segment(self.segments[-1].position())


    def move(self):
        for i in range(len(self.segments)-1, 0, -1):
            newX = self.segments[i-1].xcor()
            newY = self.segments[i-1].ycor()
            self.segments[i].goto(newX, newY)
        self.head.forward(20)


    def up(self):
        self.head.setheading(90)

    def down(self):
        self.head.setheading(270)


    def left(self):
        self.head.setheading(180)


    def right(self):
        self.segments[0].setheading(0)




