import turtle, pandas
from turtle import Turtle

screen = turtle.Screen()
screen.title("U.S. States Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

correct_guesses = []
score = 0
while len(correct_guesses) <= 50:
    answer_state = screen.textinput(title=f"{len(correct_guesses)}/50 States Correct",
                                    prompt="What's another state's name?").title()

    data = pandas.read_csv("50_states.csv")
    states_list = data.state.to_list()
    if answer_state == "Exit":
        states_to_learn = []
        for state in states_list:
            if state not in correct_guesses:
                states_to_learn.append(state)
                data = pandas.DataFrame(states_to_learn)
                data.to_csv("states_to_learn.csv")
        break
    for state in states_list:
        if state == answer_state:
            correct_guesses.append(answer_state)
            score += 1
            x_cor = data[data.state == answer_state].x.item()
            y_cor = data[data.state == answer_state].y.item()
            turtle = Turtle()
            turtle.penup()
            turtle.hideturtle()
            turtle.goto(x_cor, y_cor)
            turtle.write(answer_state)

screen.exitonclick()


