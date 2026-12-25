import turtle
from turtle import Turtle


class ScoreBoard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        with open("data.txt") as high_score:
            self.high_score = int(high_score.read())
        self.color("white")
        self.penup()
        self.goto(0, 235)
        self.update_score()
        self.hideturtle()


    def update_score(self):
        self.clear()
        self.write(f"Score: {self.score} Highest Score: {self.high_score}", align="center", font=("Courier", 24, "normal"))


    def highest_score(self):
        if self.score >= self.high_score:
            self.high_score = self.score
            with open("data.txt", mode="w") as highest_score:
                highest_score.write(f"{self.high_score}")
        self.score = 0
        self.update_score()

    #def GameOver(self):
    #    self.goto(0, 0)
    #   self.write("GAME OVER", align="center", font=("Courier", 24, "normal"))


    def increase_score(self):
        self.score += 1
        self.clear()
        self.update_score()



