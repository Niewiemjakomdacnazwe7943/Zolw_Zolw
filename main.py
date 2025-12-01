import turtle as t

def start():
    zolw.penup()
    zolw.rt(180)


def rysujtrojkatrgb():
    kolory = ("red", "green", "blue")
    zolw.clear()
    zolw.home()
    zolw.pendown()
    for kolor in kolory:
        zolw.color(kolor)
        zolw.forward(200)
        zolw.rt(120)


def rysujkolo():
    zolw.width(4)
    zolw.speed(1)
    zolw.setheading(180)
    for _ in range(90):
        zolw.forward(2)
        zolw.rt(4)


def rysujodwrotnekolo():
    zolw.width(4)
    zolw.speed(1)
    zolw.setheading(-180)
    for _ in range(90):
        zolw.forward(2)
        zolw.rt(-4)


def rysujlogo():
    zolw.clear()
    zolw.penup()
    zolw.goto(-150,50)
    zolw.setheading(180)
    zolw.penup()
    zolw.forward(40)
    zolw.pendown()
    zolw.color("blue")
    rysujkolo()
    zolw.setheading(90)
    zolw.penup()
    zolw.forward(29)
    zolw.setheading(-45)
    zolw.forward(29 * 1.7)
    zolw.setheading(-90)
    zolw.forward(29)
    zolw.pendown()
    zolw.color("yellow")
    rysujkolo()
    zolw.setheading(90)
    zolw.penup()
    zolw.forward(29)
    zolw.setheading(45)
    zolw.forward(29 * 1.7)
    zolw.setheading(90)
    zolw.forward(29)
    zolw.pendown()
    zolw.color("black")
    rysujodwrotnekolo()
    zolw.setheading(-90)
    zolw.penup()
    zolw.forward(29)
    zolw.setheading(-45)
    zolw.forward(29 * 1.7)
    zolw.setheading(-90)
    zolw.forward(29)
    zolw.pendown()
    zolw.color("green")
    rysujkolo()
    zolw.setheading(90)
    zolw.penup()
    zolw.forward(29)
    zolw.setheading(45)
    zolw.forward(29 * 1.7)
    zolw.setheading(90)
    zolw.forward(29)
    zolw.pendown()
    zolw.color("red")
    rysujodwrotnekolo()

ksztalt = input("Co rysujemy? (Trójkąt, koło, logo): ").strip().lower()
zolw = t.Turtle()
start()
if ksztalt == "trójkąt":
    rysujtrojkatrgb()
elif ksztalt == "koło":
    rysujkolo()
elif ksztalt == "logo":
    rysujlogo()
else:
    exit(1)

zolw.screen.mainloop()
