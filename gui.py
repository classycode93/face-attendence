import tkinter as tk
from tkcalendar import DateEntry
import os

# ---------- Functions ----------
def register():
    os.system("python register.py")

def train():
    os.system("python train.py")

def attendance():
    selected_date = cal.get_date()
    os.system(f"python attendance.py {selected_date}")

def search():
    selected_date = cal.get_date()
    os.system(f"python search.py {selected_date}")

# ---------- GUI Window ----------
root = tk.Tk()
root.title("Face Recognition Attendance System")
root.geometry("420x520")
root.resizable(False, False)

# ---------- Title ----------
title = tk.Label(
    root,
    text="Face Recognition\nAttendance System",
    font=("Arial", 18, "bold")
)
title.pack(pady=15)

# ---------- Calendar ----------
date_label = tk.Label(
    root,
    text="Select Date",
    font=("Arial", 12, "bold")
)
date_label.pack(pady=5)

cal = DateEntry(
    root,
    width=18,
    font=("Arial", 12),
    background="darkblue",
    foreground="white",
    borderwidth=2,
    date_pattern="yyyy-mm-dd"
)
cal.pack(pady=10)

# ---------- Buttons ----------
btn_register = tk.Button(
    root, text="Register Student",
    font=("Arial", 14),
    width=24,
    command=register
)
btn_register.pack(pady=8)

btn_train = tk.Button(
    root, text="Train Model",
    font=("Arial", 14),
    width=24,
    command=train
)
btn_train.pack(pady=8)

btn_attendance = tk.Button(
    root, text="Take Attendance",
    font=("Arial", 14),
    width=24,
    command=attendance
)
btn_attendance.pack(pady=8)

btn_search = tk.Button(
    root, text="Search Attendance",
    font=("Arial", 14),
    width=24,
    command=search
)
btn_search.pack(pady=8)

btn_exit = tk.Button(
    root, text="Exit",
    font=("Arial", 14),
    width=24,
    command=root.destroy
)
btn_exit.pack(pady=15)

# ---------- Run ----------
root.mainloop()
