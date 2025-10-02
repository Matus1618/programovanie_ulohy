import random
import tkinter
canvas = tkinter.Canvas(width=600, height=300, bg='black')
canvas.pack()


def pozicia():
    x = 30
    vysky = ("31","62","125","250","500","1K","2K","4K","8K","16K")
    for i in vysky:
        canvas.create_text(x, 280, text=i, fill="green",font="Arial 10 bold")
        x += 45
    canvas.create_text(x,280,text="[HZ]",fill="green",font="Arial 10 bold")

def kresli():
    x = 30
    y = 250
    for i in range(10):
        vyska = random.randint(50, 250)
        canvas.create_line(x, y, x, y - vyska, fill="green", width=30)
        x += 45
    canvas.after(1000, kresli)

pozicia()
kresli()
canvas.mainloop()