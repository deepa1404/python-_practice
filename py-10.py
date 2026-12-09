import tkinter as tk
from tkinter import ttk,messagebox
from pathlib import Path
import csv

def submit():
    name = name_entry.get().strip()
    usn = usn_entry.get().strip()
    course = course_box.get().strip()


    if not name or not course:
        messagebox.showwarning(
            "validation",
            "complete all fields"
        )
        return
    exists = Path("students.csv").exists()
    with open("students.csv","a",newline ="", encoding = "utf-8") as f:
        writer = csv.writer(f)

        if not exists:
            writer.writerow(["name","usn","course"])
        writer.writerow([name,usn,course])
    messagebox.showinfo("success","Student saved")
    clear_form()


def clear_form():
    name_entry.delete(0,tk.END)
    usn_entry.delete(0,tk.END)
    course_box.set("")

root = tk.Tk()
root.title("Student Registration")
root.geometry("400x300")

tk.Label(root, text="Student registration", font=("Arial", 16,"bold")).grid(row=0, column=0, columnspan=2, pady=12)

tk.Label(root,text ="name").grid(row = 1,column =0)
name_entry = tk.Entry(root)
name_entry.grid(row = 1,column =1)

tk.Label(root,text = "USN").grid(row = 2,column = 0)
usn_entry = tk.Entry(root)
usn_entry.grid(row = 2,column = 1)

tk.Label(root,text = "Course").grid(row = 3,column =0)
course_box = ttk.Combobox(root,values = ["BCA","BSC","MCA"])
course_box.grid(row = 3,column = 1)

tk.Button(root,text ="Submit",command = submit).grid(row = 4,column= 0,pady =15)
tk.Button(root,text = "clear",command =clear_form).grid(row = 4 ,column = 1)

root.mainloop()


