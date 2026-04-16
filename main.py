import turtle
import pandas

screen = turtle.Screen()
screen.title("US States Game")

image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

data = pandas.read_csv("50_states.csv")

count = 0
correct_ans = []

while count < 50:
    answer_state = screen.textinput("Guess the State", f"{count}/50 guessed correct")

    # Handle cancel or exit
    if answer_state is None or answer_state.lower() == "exit":
        missing_states = []

        for state in data["state"]:
            if state not in correct_ans:
                missing_states.append(state)

        print(missing_states)

        # Save to CSV
        new_data = pandas.DataFrame(missing_states)
        new_data.to_csv("states_to_learn.csv")

        break

    answer_state = answer_state.title()

    # Check if valid and not already guessed
    if answer_state in data["state"].values and answer_state not in correct_ans:

        chosen_state = data[data["state"] == answer_state]

        x = int(chosen_state["x"].iloc[0])
        y = int(chosen_state["y"].iloc[0])

        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        t.goto(x, y)
        t.write(answer_state, font=("Arial", 12, "normal"))

        correct_ans.append(answer_state)
        count += 1

screen.exitonclick()