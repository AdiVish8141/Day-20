from turtle import Screen
import winsound
from snake_game import Snake
from food import Food
from scoreboard import ScoreCard

screen = Screen()
screen.setup(width=600, height=600)
screen.title("my snake game")
screen.bgcolor("black")
screen.tracer(0)

snake = Snake()
food = Food()
scoreboard: ScoreCard = ScoreCard()
screen.listen()

screen.onkey(fun=snake.move_right,key="Right")
screen.onkey(fun=snake.move_up,key="Up")
screen.onkey(fun=snake.move_left,key="Left")
screen.onkey(fun=snake.move_down,key="Down")
game_is_on = True
while game_is_on:
    screen.update()
    snake.move()
    if snake.head.distance(food)<15:
        food.refresh()
        winsound.Beep(1000,300)
        snake.extend()
        scoreboard.increase_score()

    for segment in snake.segment[3:]:
        if snake.head.distance(segment) < 10:
            scoreboard.reset()
            snake.reset()

    if snake.head.xcor() < - 300 or  snake.head.xcor() > 300 or  snake.head.ycor() < - 300 or  snake.head.ycor() > 300:
        scoreboard.reset()
        snake.reset()



screen.exitonclick()
# this the point for the next topic that's the list sliceing of list and tuples
# for i in list[1:2:3] the one is for the starting number the sec fir the ending and third for the difference between
# each one of them
