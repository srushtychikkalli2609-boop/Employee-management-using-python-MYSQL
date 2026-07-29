from tkinter import *
from tkinter import ttk
import mysql.connector as sql
import subprocess

# ---------------- DATABASE CONNECTION ----------------
def get_connection():
    return sql.connect(
        host="localhost",
        database="emp_mgt",
        user="root",
        password=""
    )

# ---------------- MAIN WINDOW ----------------
window = Tk()
window.title("Employee Management System")
window.geometry("500x420")
window.resizable(False, False)

# ---------------- HEADING ----------------
Label(window,
      text="Employee Management System",
      bg="green",
      fg="white",
      font=("Arial", 15, "bold"),
      width=40).pack(pady=10)

# ---------------- MAIN FRAME ----------------
main = Frame(window)
main.pack()

# ---------------- LABEL FRAME ----------------
label_frame = Frame(main, bg="yellow", padx=15, pady=10)
label_frame.grid(row=0, column=0, padx=10)

Label(label_frame, text="Ecode:", bg="yellow").grid(row=0, column=0, sticky=W, pady=5)
Label(label_frame, text="Name:", bg="yellow").grid(row=1, column=0, sticky=W, pady=5)
Label(label_frame, text="Department:", bg="yellow").grid(row=2, column=0, sticky=W, pady=5)
Label(label_frame, text="Gr Salary:", bg="yellow").grid(row=3, column=0, sticky=W, pady=5)
Label(label_frame, text="Role:", bg="yellow").grid(row=4, column=0, sticky=W, pady=5)

# ---------------- ENTRY FRAME ----------------
entry_frame = Frame(main)
entry_frame.grid(row=0, column=1, padx=10)

txt1 = Entry(entry_frame, width=25)
txt2 = Entry(entry_frame, width=25)

dept_combo = ttk.Combobox(entry_frame, width=22, state="readonly")
dept_combo["values"] = ("FN01", "HR01", "MK01", "IT01")
dept_combo.current(0)

txt4 = Entry(entry_frame, width=25)
txt5 = Entry(entry_frame, width=25)

txt1.grid(row=0, column=0, pady=5)
txt2.grid(row=1, column=0, pady=5)
dept_combo.grid(row=2, column=0, pady=5)
txt4.grid(row=3, column=0, pady=5)
txt5.grid(row=4, column=0, pady=5)

# ---------------- STATUS ----------------
status = Label(window, text="", font=("Arial", 10))
status.pack(pady=5)

# ---------------- CLEAR ----------------
def clear():
    txt1.delete(0, END)
    txt2.delete(0, END)
    txt4.delete(0, END)
    txt5.delete(0, END)
    dept_combo.current(0)

# ---------------- ADD ----------------
def add_emp():
    db = None
    cur = None
    try:
        db = get_connection()
        cur = db.cursor()

        cur.execute(
            "INSERT INTO emp_det(ecode,ename,dcode,gr_salary,role) VALUES(%s,%s,%s,%s,%s)",
            (txt1.get(), txt2.get(), dept_combo.get(), txt4.get(), txt5.get())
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

# ---------------- SEARCH ----------------
def search_emp():
    db = None
    cur = None
    try:
        db = get_connection()
        cur = db.cursor()

        cur.execute(
            "SELECT ename,dcode,gr_salary,role FROM emp_det WHERE ecode=%s",
            (txt1.get(),)
        )

        row = cur.fetchone()

        if row:
            txt2.delete(0, END)
            txt2.insert(0, row[0])

            dept_combo.set(row[1])

            txt4.delete(0, END)
            txt4.insert(0, row[2])

            txt5.delete(0, END)
            txt5.insert(0, row[3])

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

# ---------------- UPDATE ----------------
def update_emp():
    db = None
    cur = None
    try:
        db = get_connection()
        cur = db.cursor()

        cur.execute(
            """UPDATE emp_det
               SET ename=%s,dcode=%s,gr_salary=%s,role=%s
               WHERE ecode=%s""",
            (txt2.get(),
             dept_combo.get(),
             txt4.get(),
             txt5.get(),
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

# ---------------- DELETE ----------------
def delete_emp():
    db = None
    cur = None
    try:
        db = get_connection()
        cur = db.cursor()

        cur.execute(
            "DELETE FROM emp_det WHERE ecode=%s",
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

# ---------------- BACK ----------------
def back():
    window.destroy()
    subprocess.Popen(["python", "dashboard.py"])

# ---------------- BUTTONS ----------------
button_frame = Frame(window)
button_frame.pack(pady=10)

Button(button_frame,
       text="Add",
       bg="blue",
       fg="white",
       width=12,
       command=add_emp).grid(row=0, column=0, padx=20, pady=5)

Button(button_frame,
       text="Search",
       bg="green",
       fg="white",
       width=12,
       command=search_emp).grid(row=0, column=1, padx=20, pady=5)

Button(button_frame,
       text="Update",
       bg="orange",
       fg="black",
       width=12,
       command=update_emp).grid(row=1, column=0, padx=20, pady=5)

Button(button_frame,
       text="Delete",
       bg="red",
       fg="white",
       width=12,
       command=delete_emp).grid(row=1, column=1, padx=20, pady=5)

Button(button_frame,
       text="Back",
       bg="gray",
       fg="white",
       width=12,
       command=back).grid(row=2, column=0, padx=20, pady=5)

Button(button_frame,
       text="Clear",
       width=12,
       command=clear).grid(row=2, column=1, padx=20, pady=5)

window.mainloop()
