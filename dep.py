from tkinter import *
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
window.title("Department Management System")
window.geometry("500x350")
window.resizable(False, False)

# ---------- Heading ----------
Label(window,
      text="Department Management System",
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

Label(left, text="Department Code", bg="yellow").grid(row=0, column=0, sticky=W, pady=5)
Label(left, text="Department Name", bg="yellow").grid(row=1, column=0, sticky=W, pady=5)
Label(left, text="Location", bg="yellow").grid(row=2, column=0, sticky=W, pady=5)

# ---------- Entries ----------
right = Frame(main)
right.grid(row=0, column=1)

txt1 = Entry(right, width=25)
txt2 = Entry(right, width=25)
txt3 = Entry(right, width=25)

txt1.grid(row=0, column=0, pady=5)
txt2.grid(row=1, column=0, pady=5)
txt3.grid(row=2, column=0, pady=5)

# ---------- Status ----------
status = Label(window, text="", width=35)
status.pack(pady=5)

# ---------- Clear ----------
def clear():
    txt1.delete(0, END)
    txt2.delete(0, END)
    txt3.delete(0, END)

# ---------- Back ----------
def back():
    window.destroy()
    subprocess.Popen([sys.executable, "dashboard.py"])

# ---------- Add ----------
def add_dept():
    db = None
    cur = None
    try:
        db = get_connection()
        cur = db.cursor()

        query = """
        INSERT INTO dep_det(dcode,dname,location)
        VALUES(%s,%s,%s)
        """

        cur.execute(query, (
            txt1.get(),
            txt2.get(),
            txt3.get()
        ))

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
def search_dept():
    db = None
    cur = None
    try:
        db = get_connection()
        cur = db.cursor()

        cur.execute(
            "SELECT dname,location FROM dep_det WHERE dcode=%s",
            (txt1.get(),)
        )

        row = cur.fetchone()

        if row:
            txt2.delete(0, END)
            txt2.insert(0, row[0])

            txt3.delete(0, END)
            txt3.insert(0, row[1])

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
def update_dept():
    db = None
    cur = None
    try:
        db = get_connection()
        cur = db.cursor()

        query = """
        UPDATE dep_det
        SET dname=%s,
            location=%s
        WHERE dcode=%s
        """

        cur.execute(query, (
            txt2.get(),
            txt3.get(),
            txt1.get()
        ))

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
def delete_dept():
    db = None
    cur = None
    try:
        db = get_connection()
        cur = db.cursor()

        cur.execute(
            "DELETE FROM dep_det WHERE dcode=%s",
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
       command=add_dept).grid(row=0, column=0, padx=15, pady=5)

Button(btn, text="Search",
       bg="green", fg="white",
       width=12,
       command=search_dept).grid(row=0, column=1, padx=15, pady=5)

Button(btn, text="Update",
       bg="orange",
       width=12,
       command=update_dept).grid(row=1, column=0, padx=15, pady=5)

Button(btn, text="Delete",
       bg="red", fg="white",
       width=12,
       command=delete_dept).grid(row=1, column=1, padx=15, pady=5)

Button(btn, text="Back",
       bg="gray", fg="white",
       width=12,
       command=back).grid(row=2, column=0, padx=15, pady=5)

Button(btn, text="Clear",
       width=12,
       command=clear).grid(row=2, column=1, padx=15, pady=5)

window.mainloop()
