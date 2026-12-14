from tkinter import *
from tkinter import messagebox





root = Tk()
root.title("Denomination Countor")
root.configure(bg="light blue")
root.geometry("650x400")








label1 = Label(
    root,
    text="Hey User Wellcome tp the Denomination Counter Application.",
)
label1.place(relx=0.5,y=340,anchor=CENTER)





def msg():
    MsgBox = messagebox.showinfo(
        "Alert",
        "do you want to use this application"
    )
    if MsgBox == "ok":
        topwin()


        


    
    
button1 = Button(
    root,
    text="Let's get started!",
    command=msg,
    bg="light blue",
    fg="black",relief="raised"
)
button1.place(x=260, y=360)




def topwin():
    top=Toplevel()
    top.title("denomination calculator")
    top.configure(bg="light grey")
    top.geometry("600x350+50+50")

    label = Label(top,text="Enter total amount",bg="white")
    entry=Entry(top)


    lb1 = Label(
     top,
     text="here are the number of notes for each denomination",
     bg="white",
     fg="black",relief="raised"
                    )
    l1 = Label(top,text="2000",bg="white",fg="black",relief="raised")
    l2 = Label(top,text="500",bg="white",fg="black",relief="raised")
    l3 = Label(top,text="100",bg="white",fg="black",relief="raised")
    l4 = Label(top,text="amount left",bg="white",fg="black",relief="raised")
    l5 = Label(top,text="enter your name",bg="white",fg="black",relief="groove")
    
    
    
    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)
    t4 = Entry(top)
    t5 = Entry(top)
    
    
    def calculator():
        try:
            amount = int(entry.get())

            note2000 = amount // 2000
            amount %= 2000

            note500 = amount // 500
            amount %= 500

            note100 = amount //100
            amount %= 100

            
            t1.delete(0,END)
            t2.delete(0,END)
            t3.delete(0,END)
            t4.delete(0,END)
            
            t1.insert(END, str(note2000))
            t2.insert(END, str(note500))
            t3.insert(END, str(note100))
            t4.insert(END, amount)
        except ValueError:
            messagebox.showerror("Error","please enter a vaild number.(no alphabets allowed)")

    btn = Button(
        top,
        text="Calculate your number",
        command=calculator,
        bg="light grey",
        fg="black",relief="raised"
    )




    label.place(x=200,y=50)
    entry.place(x=200,y=80)
    btn.place(x=240,y=120)

    lb1.place(x=140,y=170)

    l1.place(x=180,y=200)
    l2.place(x=180,y=230)
    l3.place(x=180,y=260)
    l4.place(x=180,y=290)
    l5.place(x=120,y=22)
    
    t1.place(x=270,y=200)
    t2.place(x=270,y=230)
    t3.place(x=270,y=260)
    t4.place(x=270,y=290)
    t5.place(x=240,y=18)
    
    top.mainloop()





root.mainloop()




        




















