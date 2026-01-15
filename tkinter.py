from tkinter import *

root = Tk()
root.geometry("400x300")
root.title("main")

def topwin():

    top = Toplevel(root)
    top.geometry("180x100")
    top.title("toplevel")

    l2 = Label(top, text="This is toplevel window")
    l2.pack(pady=10)

l = Label(root, text="This is root window")
btn = Button(root, text="Click here to open another window", command=topwin)

l.pack(pady=10)
btn.pack(pady=10)

root.mainloop()