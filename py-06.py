import tkinter as tk

def show():
    result.config(text="button clicked successfully")

root = tk.Tk()
root.title("button example")
result =tk.Label(root, text ="click the button")
result.pack()
btn = tk.Button(root,text = "click me",command = show)
btn.pack()
root.mainloop()