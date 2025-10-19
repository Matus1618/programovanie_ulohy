import tkinter as tk

def otvor_canvas2():
    okno2 = tk.Toplevel(root)
    okno2.title("Canvas 1")

    canvas2 = tk.Canvas(okno2, width=300, height=300, bg='lightyellow')
    canvas2.pack(padx=10, pady=10)

    v = tk.IntVar(value=1)

    frame = tk.Frame(canvas2)
    frame.pack(fill="both", expand=True)

    label1 = tk.Label(frame, text="Tu je radiobutton")
    label1.pack()

    tk.Radiobutton(frame, text='kruh', variable=v, value=1).pack(anchor='w')
    tk.Radiobutton(frame, text='štvorec', variable=v, value=2).pack(anchor='w')
    tk.Radiobutton(frame, text='čiara', variable=v, value=3).pack(anchor='w')
    tk.Radiobutton(frame, text='text', variable=v, value=4).pack(anchor='w')

    canvas2.create_window(150, 60, window=frame)

    def klik(sur):
        typ = v.get()
        if typ == 1:
            canvas2.create_oval(sur.x-10, sur.y-10, sur.x+10, sur.y+10)
        elif typ == 2:
            canvas2.create_rectangle(sur.x-10, sur.y-10, sur.x+10, sur.y+10)
        elif typ == 3:
            canvas2.create_line(sur.x-10, sur.y, sur.x+10, sur.y)
        elif typ == 4:
            canvas2.create_text(sur.x, sur.y, text=f"[{sur.x}, {sur.y}]")

    canvas2.bind('<Button-1>', klik)


def otvor_canvas3():
    okno3 = tk.Toplevel(root)
    okno3.title("Canvas 2")

    canvas3 = tk.Canvas(okno3, widt=400, height=300, bg="lightgreen")
    canvas3.pack(padx=10, pady=10)

    frame = tk.Frame(canvas3)
    frame.pack(fill="both", expand=True)

    label1 = tk.Label(frame, text="Tu je checkbutton")
    label1.pack()

    def vypis():
        predmety = predmet1.get() + ' ' + predmet2.get() + ' ' + predmet3.get()
        predmety = predmety.strip()
        print('Práve máte vybraté predmety:', predmety)
        
    label2 = tk.Label(frame, text='Z ktorého predmetu idete maturovať?')
    label2.pack()
    predmet1 = tk.StringVar()
    checkbutton1 = tk.Checkbutton(frame, text='slovenský jazyk a literatúra',onvalue='SJL', offvalue='', variable=predmet1,command=vypis)
    checkbutton1.pack(anchor='w')
    predmet2 = tk.StringVar()
    checkbutton2 = tk.Checkbutton(frame, text='anglický jazyk', onvalue='AJ',offvalue='', variable=predmet2, command=vypis)
    checkbutton2.pack(anchor='w')
    predmet3 = tk.StringVar()
    checkbutton3 = tk.Checkbutton(frame, text='nemecký jazyk', onvalue='NJ',offvalue='', variable=predmet3, command=vypis)
    checkbutton3.pack(anchor='w')

    canvas3.create_window(150, 60, window=frame)

def otvor_canvas4():
    okno4 = tk.Toplevel(root)
    okno4.title("Canvas 3")

    canvas4 = tk.Canvas(okno4, width=440, height=200, bg='lightgreen')
    canvas4.pack()

    label1 = tk.Label(okno4, text="Tu je Scale")
    label1.pack()

    rx, ry = 100, 50
    x, y = 200, 100

    canvas4.create_oval(x - rx, y - ry, x + rx, y + ry, width=5, outline='green', tags='oval')

    def prekresli():
        canvas4.coords('oval', [x - rx, y - ry, x + rx, y + ry])

    def zmena1(value):
        nonlocal rx
        rx = int(value)
        prekresli()

    def zmena2(value):
        nonlocal ry
        ry = int(value)
        prekresli()

    scale1 = tk.Scale(okno4, from_=10, to=200, orient='horizontal',length=400, command=zmena1)
    
    scale1.pack()
    scale1.set(rx)

    scale2 = tk.Scale(okno4, from_=10, to=100, orient='vertical',length=200, command=zmena2)
    
    scale2.place(x=400, y=0)
    scale2.set(ry)

def otvor_canvas5():
    okno5 = tk.Toplevel(root)
    okno5.title("Canvas 4")

    label1 = tk.Label(okno5, text="Tu je Scrollbar")
    label1.pack()

    text1 = tk.Text(okno5, height=5, width=30)
    text1.pack(side='left')

    scrollbar1 = tk.Scrollbar(okno5)
    scrollbar1.pack(side='right', fill='y')

    scrollbar1.config(command=text1.yview)
    text1.config(yscrollcommand=scrollbar1.set)

    f = open('score.txt', 'r')
    for riadok in f:
        text1.insert('end', riadok)
    f.close()

def otvor_canvas6():
    okno6 = tk.Toplevel(root)
    okno6.title("Canvas 5")

    canvas6 = tk.Canvas(okno6, width=400, height=300)
    canvas6.pack(padx=10, pady=10)

    label1 = tk.Label(okno6, text="Tu je Listbox")
    label1.pack()

    def prefarbi(event):
        oznacene = listbox1.curselection()
        canvas6['bg'] = listbox1.get(oznacene[0])
        
    def pridaj():
        listbox1.insert('end', entry1.get())
        
    def vymaz():
        oznacene = listbox1.curselection()
        if len(oznacene) == 1:
            listbox1.delete(oznacene[0])
            
    listbox1 = tk.Listbox(okno6)
    listbox1.pack()
        
    farby = ['red', 'green', 'blue', 'orange', 'yellow', 'white']
        
    for prvok in farby:
        listbox1.insert('end', prvok)
        
    listbox1.bind('<Double-Button-1>', prefarbi)
    
    label2 = tk.Label(okno6, text='Napíš názov farby:')
    label2.pack()
    entry1 = tk.Entry(okno6)
    entry1.pack()
    button1 = tk.Button(okno6, text='Pridaj farbu', command=pridaj)
    button1.pack()
    button2 = tk.Button(okno6, text='Vymaž označenú farbu', command=vymaz)
    button2.pack()

def otvor_canvas7():
    # vytvorí nové okno
    okno7 = tk.Toplevel(root)
    okno7.title("Canvas 6")

    # vytvorí nový canvas v tomto okne
    canvas7 = tk.Canvas(okno7, widt=400, height=300, bg="#DAB1DA")
    canvas7.pack(padx=10, pady=10)



# hlavné okno
root= tk.Tk()
root.title("Hlavné okno")

# vytvoríme menu
menu_bar = tk.Menu(root)
root.config(menu=menu_bar)

# pridáe menu položku "Zobraziť"
zobrazit_menu = tk.Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Zobraziť", menu=zobrazit_menu)

# položka, ktorá otvorí nové okno s Canvasom
zobrazit_menu.add_command(label="Canvas 1", command=otvor_canvas2)
zobrazit_menu.add_command(label="Canvas 2", command=otvor_canvas3)
zobrazit_menu.add_command(label="Canvas 3", command=otvor_canvas4)
zobrazit_menu.add_command(label="Canvas 4", command=otvor_canvas5)
zobrazit_menu.add_command(label="Canvas 5", command=otvor_canvas6)
zobrazit_menu.add_command(label="Canvas 6", command=otvor_canvas7)

# hlavný canvas v hlavnom okne
canvas1 = tk.Canvas(root, width=400, height=300, bg="white")
canvas1.pack(padx=10, pady=10)
canvas1.create_text(200,30, text="TOTO JE HLAVNÉ OKNO",font=("Arial", 14, "bold"))
canvas1.create_text(200,110, text="Rozcestník:\nCanvas 1 - Radiobutton\nCanvas 2 - Checkbutton\nCanvas 3 - Scale\nCanvas 4 - Scrollbar\nCanvas 5 -Listbox\nCanvas 6 -",font=("Arial", 10, "bold"))


canvas1.mainloop()