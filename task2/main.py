import turtle


ANGLE_LEFT  = 35
ANGLE_RIGHT = 35
RATIO       = 0.72
COLOR       = "#9b2c2c"

def draw_branch(t: turtle.Turtle, length: float, level: int):
    if level == 0:
        return

    t.pensize(max(1, level // 2))
    t.forward(length)

    pos = t.position()
    heading = t.heading()

    t.left(ANGLE_LEFT)
    draw_branch(t, length * RATIO, level - 1)

    t.penup(); t.setposition(pos); t.setheading(heading); t.pendown()

    t.right(ANGLE_RIGHT)
    draw_branch(t, length * RATIO, level - 1)

    t.penup()
    t.setposition(pos)
    t.setheading(heading)
    t.pendown()
    t.backward(length)


def main():
    try:
        level = int(input("Вкажіть рівень рекурсії (0-12 рекомендовано): ").strip() or "9")
    except ValueError:
        level = 9
    level = max(0, min(level, 12))  


    screen = turtle.Screen()
    screen.title(f"Дерево Піфагора (рівень {level})")
    screen.setup(width=900, height=900)
    screen.tracer(False)

    t = turtle.Turtle(visible=False)
    t.speed(0)
    t.color(COLOR)


    t.penup()
    t.setposition(0, -350)
    t.setheading(90)
    t.pendown()

    start_len = 180

    draw_branch(t, start_len, level)

    screen.tracer(True)
    turtle.done()


if __name__ == "__main__":
    main()