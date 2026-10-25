from tkinter import *



root = Tk()
root.title('Login app')
root.geometry('400x400')


frame = Frame(master=root,height=200,width=360, bg="#d2d7da")



ilb1 = Label(frame,text="Full name",bg="#3895d3",fg='white',width=12)
ilb2 = Label(frame,text= "Email Id",bg="#3895d3", fg='white',width=12)
ilb3 = Label(frame,text= "Enter password",bg="#3895d3", fg='white',width=12)


name_entry = Entry(frame)
email_entry = Entry(frame)
pass_entry = Entry(frame,show="*")


def display():
    name = name_entry.get()
    greet = "hey "+name
    message = "\nCongratulations for your new account!"
    textbox.insert(END,greet)
    textbox.insert(END,message)


textbox = Text(bg="#BEBEBE",fg="white",font=(22))


btn = Button(text="Create Account",command=display,bg="white")


frame.place(x=20,y=0)
ilb1.place(x=20,y=20)
name_entry.place(x=150,y=20)
ilb2.place(x=20,y=80)
email_entry.place(x=150,y=80)
ilb3.place(x=20,y=140)
pass_entry.place(x=150,y=140)
btn.place(x=130,y=210)
textbox.place(y=250)


root.mainloop()

