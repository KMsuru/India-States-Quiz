import turtle
import pandas

screen = turtle.Screen()
screen.title("India State Quiz")
image = "image.gif"
screen.addshape(image)
turtle.shape(image)

data = pandas.read_csv("indian_states.csv")
all_states = data.state.to_list()
guess_states = []

while len(guess_states) < len(all_states):
    answer_state = screen.textinput(title= f"{len(guess_states)}/30 States correct",
                                    prompt="What's the another state name?").title()

    if answer_state == "Exit":
        missing_state = []
        for state in all_states:
            if state not in guess_states:
                missing_state.append(state)
        new_data = pandas.DataFrame(missing_state)
        new_data.to_csv("start_to_learn.csv")
        break

    if answer_state in all_states:
        guess_states.append(answer_state)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data = data[data.state == answer_state]
        t.goto(int(state_data.x.item()), int(state_data.y.item()))
        t.write(answer_state)
