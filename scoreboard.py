from importlib.resources import contents
from turtle import Turtle
with open("highscore.txt",mode="r") as f:
    content = f.read()


class ScoreCard(Turtle):
    def __init__(self):
        super().__init__()
        self.score_card = 0
        self.high_score = int(content)
        self.hideturtle()
        self.penup()
        self.color("white")
        self.goto(0, 265)
        self.update_score()



    def update_score(self):
        self.clear()
        self.write(f"Score:{self.score_card} HighScore:{self.high_score}",align="center",font=("Arial",24,'normal'))

    def reset(self):
        if self.score_card > self.high_score :
            self.high_score =self.score_card
            with open("highscore.txt",mode="w") as f:
                f.write(f"{self.high_score}")
        self.score_card = 0
        self.update_score()


    def increase_score(self):
        self.score_card += 1
        self.clear()
        self.update_score()

