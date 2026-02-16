from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk


root=Tk()
root.title("Denomination Calculator")
root.geometry("650x400")
root.configure(bg="lightblue")
uploaded_image = Image.open("app_img.jpg")
uploaded_image = uploaded_image.resize((300, 300))
img = ImageTk.PhotoImage(uploaded_image)
img_label = Label(root, image=img)
img_label.place(x=180, y=20)
label1=Label(root,
text="Hi user! Welcome to Denomination Calculator Application",bg="lightblue",font=("Arial",12))
label1.place(relx=0.5, y=340, anchor=CENTER)


def msg():
    msg=messagebox.showinfo("Alert","Do you want to calculate the denomination?")
    if msg=="ok":
        topWin()
button1=Button(root,text="Let's Calculate!",command=msg, bg="brown", fg="white", font=("Arial", 12))
button1.place(x=260, y=360)

def topWin():
    top=Toplevel()
    top.title("Denomination Calculator")
    top.geometry("600x400")
    top.configure(bg="lightblue")

    label=Label(top,text="Enter the amount to calculate the denomination",bg="lightblue",font=("Arial",12))
    entry=Entry(top, width=20)
    lbl=Label(top,text="Here are the denominations",bg="lightblue",font=("Arial",12))
    
    l1=Label(top,text="2000",bg="lightblue",font=("Arial",12))
    l2=Label(top,text="500",bg="lightblue",font=("Arial",12))
    l3=Label(top,text="100",bg="lightblue",font=("Arial",12))

    t1=Entry(top, width=10)
    t2=Entry(top, width=10)
    t3=Entry(top, width=10)
    


    def calculator():
        try:
            global amount
            amount=int(entry.get())
            note2000=amount//2000
            amount=amount%2000
            note500=amount//500 
            amount=amount%500
            note100=amount//100
            
            t1.delete(0, END)
            t2.delete(0, END)
            t3.delete(0, END)

            t1.insert(END, str(note2000))
            t2.insert(END, str(note500))
            t3.insert(END, str(note100))
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid integer amount.")

    btn=Button(top,text="Calculate",command=calculator, bg="brown", fg="white", font=("Arial", 12))     
    
    label.place(x=230, y=50)
    entry.place(x=200, y=80)
    btn.place(x=240, y=120)
    lbl.place(x=140, y=170)

    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)

    t1.place(x=270, y=200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)
     
    top.mainloop()
root.mainloop()