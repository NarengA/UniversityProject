import turtle
import time
import random

screen = turtle.Screen()
screen.title("Snake Game")
screen.bgcolor("teal")
screen.setup(width=600, height=600)
screen.tracer(0)

head = turtle.Turtle()
head.shape("circle")
head.color("orange")
head.penup()
head.goto(0, 0)
direction = "Stop"

def go_up():
    global direction
    if direction != "down":
        direction = "up"

def go_down():
    global direction
    if direction != "up":
        direction = "down"

def go_left():
    global direction
    if direction != "right":
        direction = "left"

def go_right():
    global direction
    if direction != "left":
        direction = "right"

def stop():
    global direction
    direction = "Stop"

screen.listen()
screen.onkeypress(go_up, "Up")
screen.onkeypress(go_down, "Down")
screen.onkeypress(go_left, "Left")
screen.onkeypress(go_right, "Right")
screen.onkeypress(stop, "space")

def move():
    if direction == "up":
        head.sety(head.ycor() + 20)
    elif direction == "down":
        head.sety(head.ycor() - 20)
    elif direction == "left":
        head.setx(head.xcor() - 20)
    elif direction == "right":
        head.setx(head.xcor() + 20)

food = turtle.Turtle()
food.shape(random.choice(['square', 'triangle', 'circle']))
food.color(random.choice(['red', 'green', 'black']))
food.penup()
food.goto(0, 100)

pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
score = 0
high_score = 0
delay = 0.12

def update_score():
    pen.clear()
    pen.write(f"Score: {score}  High Score: {high_score}", align="center", font=("Courier", 22, "normal"))

update_score()

segments = []

snags = []
for _ in range(5):
    snag = turtle.Turtle()
    snag.shape("square")
    snag.color("black")
    snag.shapesize(stretch_wid=1, stretch_len=3)
    snag.penup()
    ok = False
    while not ok:
        x = random.randint(-280, 280)
        y = random.randint(-280, 280)
        if abs(x) > 40 or abs(y) > 40:
            if food.distance(x, y) > 30:
                snag.goto(x, y)
                snags.append(snag)
                ok = True

while True:
    screen.update()

    if head.xcor() > 290 or head.xcor() < -290 or head.ycor() > 290 or head.ycor() < -290:
        time.sleep(0.8)
        head.goto(0, 0)
        direction = "Stop"
        for seg in segments:
            seg.goto(1000, 1000)
        segments.clear()
        score = 0
        delay = 0.12
        update_score()

    old_head_x = head.xcor()
    old_head_y = head.ycor()
    move()

    if head.distance(food) < 20:
        x = random.randint(-270, 270)
        y = random.randint(-270, 270)
        food.goto(x, y)

        food.shape(random.choice(['square', 'triangle', 'circle']))
        food.color(random.choice(['red', 'green', 'black', 'purple', 'yellow']))

        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color(random.choice(['blue', 'yellow', 'white', 'pink']))
        new_segment.penup()
        segments.append(new_segment)

        score += 10
        if score > high_score:
            high_score = score
        delay = max(0.04, delay - 0.004)
        update_score()

    for i in range(len(segments) - 1, 0, -1):
        x = segments[i - 1].xcor()
        y = segments[i - 1].ycor()
        segments[i].goto(x, y)

    if len(segments) > 0:
        segments[0].goto(old_head_x, old_head_y)

    for seg in segments:
        if seg.distance(head) < 20:
            time.sleep(0.8)
            head.goto(0, 0)
            direction = "Stop"
            for s in segments:
                s.goto(1000, 1000)
            segments.clear()
            score = 0
            delay = 0.12
            update_score()
            break

    for snag in snags:
        if head.distance(snag) < 25:
            score -= 10
            if score < 0:
                score = 0
            x = random.randint(-280, 280)
            y = random.randint(-280, 280)
            ok = False
            while not ok:
                x = random.randint(-280, 280)
                y = random.randint(-280, 280)
                if abs(x) > 40 or abs(y) > 40:
                    if food.distance(x, y) > 30:
                        snag.goto(x, y)
                        ok = True
            update_score()
            break

    time.sleep(delay)