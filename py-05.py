import tkinter as tk


root = tk.Tk()
root.title("my first GUI")
root.geometry("500x300")
label = tk.Label(root, text="enter your name:")
name = tk.Entry(root )
label.pack(pady=20)
name.pack()

text_box = tk.Text(root, height=5, width=30)
text_box.pack(pady=20)

def display():
    print("button clicked")
    text_box.insert(tk.END, "Button clicked!\n")
BT=tk.Button(root, text="click me", command = display)

BT.pack(pady=50)

name.pack()
BT.pack(pady=50)
frame = tk.Frame(root, width=200, height=100, bg="blue")
frame.pack(pady=20)
tk.Button(frame, text="student details").pack( )
tk.Button(frame, text="submit").pack(pady = 10)
p_v=tk.IntVar()
py = tk.IntVar
tk.Checkbutton(frame, text="python", variable=p_v).pack(pady = 20)
tk.Checkbutton(frame, text="python", variable=py).pack(pady = 20)



root.mainloop()