import tkinter as tk


okno = tk.Tk()


pl = tk.Canvas(okno, width=600, height=300, bg="lightgreen")
pl.pack()


zapalky = 12
hrac = 1
kliknute = 0

def vykresli():
    pl.delete("all")
    x = 50
    for i in range(zapalky):
        pl.create_line(x, 250, x, 150, width=5, fill="orange")
        pl.create_oval(x - 5, 140, x + 5, 150, fill="red")
        x += 40
    pl.create_text(300, 40, text=f"Hráč {hrac} je na ťahu. Zostáva: {zapalky}", font=("Arial", 14))


def klik(event):
    global zapalky, hrac, kliknute
    if zapalky == 0:
        return

    zapalky -= 1
    kliknute += 1

    if zapalky == 0:
        pl.delete("all")
        pl.create_text(300, 150, text="Hráč 2 prehral!", font=("Arial", 22), fill="red")
        pl.create_text(300, 200, text="Klikni pre reštart.", font=("Arial", 12))
        pl.bind("<Button-1>", restart)
        return


    if kliknute == 3:
        kliknute = 0
        if hrac == 1:
            hrac = 2
        else:
            hrac = 1

    vykresli()

def restart(event):
    global zapalky, hrac, kliknute
    zapalky = 12
    hrac = 1
    kliknute = 0
    pl.bind("<Button-1>", klik)
    vykresli()

vykresli()

pl.bind("<Button-1>", klik)

okno.mainloop()