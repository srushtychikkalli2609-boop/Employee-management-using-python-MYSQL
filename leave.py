from tkinter import *
from tkinter import ttk
import mysql.connector as sql
import subprocess
import sys

# ---------- Database Connection ----------
def get_connection():
    return sql.connect(
        host="localhost",
        database="emp_mgt",
        user="root",
        password=""
    )

# ---------- Main Window ----------
window = Tk()
window.title("Leave Management System")
window.geometry("500x380")
window.resizable(False, False)

# ---------- Heading ----------
Label(window,
      text="Leave Management System",
      font=("Arial", 14, "bold"),
      bg="green",
      fg="white",
      width=40).pack(pady=10)

# ---------- Main Frame ----------
main = Frame(window)
main.pack()

# ---------- Labels ----------
left = Frame(main, bg="yellow", padx=15, pady=10)
left.grid(row=0, column=0, padx=10)

Label(left, text="Ecode", bg="yellow").grid(row=0, column=0, sticky=W, pady=5)
Label(left, text="Start Date", bg="yellow").grid(row=1, column=0, sticky=W, pady=5)
Label(left, text="End Date", bg="yellow").grid(row=2, column=0, sticky=W, pady=5)
Label(left, text="Reason", bg="yellow").grid(row=3, column=0, sticky=W, pady=5)
Label(left, text="Department", bg="yellow").grid(row=4, column=0, sticky=W, pady=5)

# ---------- Entries ----------
right = Frame(main)
right.grid(row=0, column=1)

txt1 = Entry(right, width=25)
txt2 = Entry(right, width=25)
txt3 = Entry(right, width=25)
txt4 = Entry(right, width=25)

dept = ttk.Combobox(right, width=22, state="readonly")
dept["values"] = ("FN01", "HR01", "MK01", "IT01")
dept.current(0)

txt1.grid(row=0, column=0, pady=5)
txt2.grid(row=1, column=0, pady=5)
txt3.grid(row=2, column=0, pady=5)
txt4.grid(row=3, column=0, pady=5)
dept.grid(row=4, column=0, pady=5)

# ---------- Status ----------
status = Label(window, text="", width=35)
status.pack()

# ---------- Clear ----------
def clear():
    txt1.delete(0, END)
    txt2.delete(0, END)
    txt3.delete(0, END)
    txt4.delete(0, END)
    dept.current(0)

# ---------- Back ----------
def back():
    window.destroy()
    subprocess.Popen([sys.executable, "dashboard.py"])

# ---------- Add ----------
def add_leave():
    db = None
    cur = None
    try:
        db = get_connection()
        cur = db.cursor()

        cur.execute(
            """INSERT INTO leave_det
            (ecode,st_date,end_date,reason,dcode)
            VALUES(%s,%s,%s,%s,%s)""",
            (txt1.get(),
             txt2.get(),
             txt3.get(),
             txt4.get(),
             dept.get())
        )

        db.commit()
        status.config(text="Record Added", bg="cyan")
        clear()

    except Exception as e:
        status.config(text=str(e), bg="red")

    finally:
        if cur:
            cur.close()
        if db:
            db.close()

# ---------- Search ----------
def search_leave():
    db = None
    cur = None
    try:
        db = get_connection()
        cur = db.cursor()

        cur.execute(
            "SELECT st_date,end_date,reason,dcode FROM leave_det WHERE ecode=%s",
            (txt1.get(),)
        )

        row = cur.fetchone()

        if row:
            txt2.delete(0, END)
            txt2.insert(0, row[0])

            txt3.delete(0, END)
            txt3.insert(0, row[1])

            txt4.delete(0, END)
            txt4.insert(0, row[2])

            dept.set(row[3])

            status.config(text="Record Found", bg="lightgreen")
        else:
            status.config(text="Record Not Found", bg="orange")

    except Exception as e:
        status.config(text=str(e), bg="red")

    finally:
        if cur:
            cur.close()
        if db:
            db.close()

# ---------- Update ----------
def update_leave():
    db = None
    cur = None
    try:
        db = get_connection()
        cur = db.cursor()

        cur.execute(
            """UPDATE leave_det
               SET st_date=%s,
                   end_date=%s,
                   reason=%s,
                   dcode=%s
               WHERE ecode=%s""",
            (txt2.get(),
             txt3.get(),
             txt4.get(),
             dept.get(),
             txt1.get())
        )

        db.commit()
        status.config(text="Record Updated", bg="lightblue")

    except Exception as e:
        status.config(text=str(e), bg="red")

    finally:
        if cur:
            cur.close()
        if db:
            db.close()

# ---------- Delete ----------
def delete_leave():
    db = None
    cur = None
    try:
        db = get_connection()
        cur = db.cursor()

        cur.execute(
            "DELETE FROM leave_det WHERE ecode=%s",
            (txt1.get(),)
        )

        db.commit()
        clear()
        status.config(text="Record Deleted", bg="pink")

    except Exception as e:
        status.config(text=str(e), bg="red")

    finally:
        if cur:
            cur.close()
        if db:
            db.close()

# ---------- Buttons ----------
btn = Frame(window)
btn.pack(pady=10)

Button(btn, text="Add",
       bg="blue", fg="white",
       width=12,
       command=add_leave).grid(row=0, column=0, padx=15, pady=5)

Button(btn, text="Search",
       bg="green", fg="white",
       width=12,
       command=search_leave).grid(row=0, column=1, padx=15, pady=5)

Button(btn, text="Update",
       bg="orange",
       width=12,
       command=update_leave).grid(row=1, column=0, padx=15, pady=5)

Button(btn, text="Delete",
       bg="red", fg="white",
       width=12,
       command=delete_leave).grid(row=1, column=1, padx=15, pady=5)

Button(btn, text="Back",
       bg="gray", fg="white",
       width=12,
       command=back).grid(row=2, column=0, padx=15, pady=5)

Button(btn, text="Clear",
       width=12,
       command=clear).grid(row=2, column=1, padx=15, pady=5)

window.mainloop()
