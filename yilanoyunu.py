import random
import turtle
puan=0
def nasuh():
    global puan
    puan=0
    if yilan.distance(yem) < 20:
        x = random.randint(-290, 290)
        y = random.randint(-290, 290)
        puan=puan+10
        yem.up()
        yem.goto(x,y)
        yem.down()
        ekran.update()
def yukari():
    nasuh()
    y=yilan.ycor()
    x=yilan.xcor()
    yilan.up()
    yilan.goto(x,y+20)
    yilan.down()
    ekran.update()
def asagi():
    nasuh()
    y = yilan.ycor()
    x = yilan.xcor()
    yilan.up()
    yilan.goto(x, y - 20)
    yilan.down()
    ekran.update()
def sag():
    nasuh()
    y = yilan.ycor()
    x = yilan.xcor()
    yilan.up()
    yilan.goto(x + 20, y)
    yilan.down()
    ekran.update()
def sol():
    nasuh()
    y = yilan.ycor()
    x = yilan.xcor()
    yilan.up()
    yilan.goto(x - 20, y)
    yilan.down()
    ekran.update()



ekran=turtle.Screen()
ekran.bgcolor("black")
ekran.setup(600,600)
ekran.tracer(0)


yilan=turtle.Turtle()
yilan.color("green")
yilan.shape("square")
yilan.pensize(20)

yem=turtle.Turtle()
yem.color("yellow")
yem.shape("circle")
yem.pensize(20)
yem.up()
yem.goto(0,200)
yem.down()
ekran.listen()
ekran.onkeypress(yukari, "Up")
ekran.listen()
ekran.onkeypress(asagi, "Down")
ekran.listen()
ekran.onkeypress(sag, "Right")
ekran.listen()
ekran.onkeypress(sol, "Left")



ekran.update()
turtle.up()
turtle.goto(-290, 280)
turtle.down()
turtle.color("red")
turtle.write("PUAN")
turtle.done()
