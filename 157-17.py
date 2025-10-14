import tkinter

canvas = tkinter.Canvas(width=600, height=400, bg="lightblue")
canvas.pack()

with open("x.txt", "r") as f:
    xs = [int(r.strip()) for r in f]

with open("y.txt", "r") as f:
    ys = [int(r.strip()) for r in f]


for i in range(len(xs)):
    x = xs[i]
    y = ys[i]
    canvas.create_oval(x - 5, y - 5, x + 5, y + 5, fill="white", outline="")
    canvas.update()

canvas.create_text(300, 370, text="Hotovo! :)", font=("Arial", 16), fill="black")

canvas.mainloop()
