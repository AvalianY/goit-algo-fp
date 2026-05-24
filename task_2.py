import turtle


def draw_pythagoras_tree(t, branch_length, level):
    if level == 0:
        return

    t.forward(branch_length)

    t.left(45)
    draw_pythagoras_tree(t, branch_length * 0.7, level - 1)

    t.right(90)
    draw_pythagoras_tree(t, branch_length * 0.7, level - 1)

    t.left(45)
    t.backward(branch_length)


def main():
    try:
        level = int(input("Введіть рівень рекурсії: "))

        if level < 0:
            print("Рівень рекурсії не може бути від’ємним.")
            return

    except ValueError:
        print("Потрібно ввести ціле число.")
        return

    screen = turtle.Screen()
    screen.title("Фрактал: дерево Піфагора")

    t = turtle.Turtle()
    t.speed(0)
    t.left(90)
    t.penup()
    t.goto(0, -250)
    t.pendown()

    draw_pythagoras_tree(t, 100, level)

    screen.mainloop()


main()