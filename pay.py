from tkinter import *
from tkinter import ttk
import mysql.connector as sql
import os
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
window.title("Payout Management System")
window.geometry("550x450")

# ---------- Heading ----------
Label(window,
      text="Payout Management System",
      font=("Arial",14,"bold"),
      bg="green",
      fg="white",
      width=45).pack(pady=10)

# ---------- Main Frame ----------
main = Frame(window)
main.pack()

# ---------- Labels ----------
left = Frame(main,bg="yellow",padx=15,pady=10)
left.grid(row=0,column=0,padx=10)

Label(left,text="Employee Code",bg="yellow").grid(row=0,column=0,sticky=W,pady=5)
Label(left,text="Employee Name",bg="yellow").grid(row=1,column=0,sticky=W,pady=5)
Label(left,text="Basic Salary",bg="yellow").grid(row=2,column=0,sticky=W,pady=5)
Label(left,text="Bonus",bg="yellow").grid(row=3,column=0,sticky=W,pady=5)
Label(left,text="PF",bg="yellow").grid(row=4,column=0,sticky=W,pady=5)
Label(left,text="Net Salary",bg="yellow").grid(row=5,column=0,sticky=W,pady=5)
Label(left,text="Department",bg="yellow").grid(row=6,column=0,sticky=W,pady=5)

# ---------- Entries ----------
right = Frame(main)
right.grid(row=0,column=1)

txt1 = Entry(right,width=25)
txt2 = Entry(right,width=25)
txt3 = Entry(right,width=25)
txt4 = Entry(right,width=25)
txt5 = Entry(right,width=25)
txt6 = Entry(right,width=25)

dept = ttk.Combobox(right,width=22,state="readonly")
dept["values"]=("FN01","HR01","MK01","IT01")
dept.current(0)

txt1.grid(row=0,column=0,pady=5)
txt2.grid(row=1,column=0,pady=5)
txt3.grid(row=2,column=0,pady=5)
txt4.grid(row=3,column=0,pady=5)
txt5.grid(row=4,column=0,pady=5)
txt6.grid(row=5,column=0,pady=5)
dept.grid(row=6,column=0,pady=5)

# ---------- Status ----------
status = Label(window,text="",width=30)
status.pack()

# ---------- Clear ----------
def clear():
    txt1.delete(0,END)
    txt2.delete(0,END)
    txt3.delete(0,END)
    txt4.delete(0,END)
    txt5.delete(0,END)
    txt6.delete(0,END)
    dept.current(0)

# ---------- Add ----------
def add_payout():
    try:
        db=get_connection()
        cur=db.cursor()

        query="""INSERT INTO payout_det
        (ecode,ename,bs_int,bn_int,pf_int,net,dcode)
        VALUES(%s,%s,%s,%s,%s,%s,%s)"""

        cur.execute(query,(
            txt1.get(),
            txt2.get(),
            txt3.get(),
            txt4.get(),
            txt5.get(),
            txt6.get(),
            dept.get()
        ))

        db.commit()
        status.config(text="Record Added",bg="cyan")
        clear()

    except Exception as e:
        status.config(text=e,bg="red")

    finally:
        cur.close()
        db.close()

# ---------- Search ----------
def search_payout():
    try:
        db=get_connection()
        cur=db.cursor()

        cur.execute("""SELECT ename,bs_int,bn_int,pf_int,net,dcode
                       FROM payout_det
                       WHERE ecode=%s""",
                    (txt1.get(),))

        row=cur.fetchone()

        if row:
            txt2.delete(0,END)
            txt2.insert(0,row[0])

            txt3.delete(0,END)
            txt3.insert(0,row[1])

            txt4.delete(0,END)
            txt4.insert(0,row[2])

            txt5.delete(0,END)
            txt5.insert(0,row[3])

            txt6.delete(0,END)
            txt6.insert(0,row[4])

            dept.set(row[5])

            status.config(text="Record Found",bg="lightgreen")

        else:
            status.config(text="Record Not Found",bg="orange")

    except Exception as e:
        status.config(text=e,bg="red")

    finally:
        cur.close()
        db.close()

# ---------- Update ----------
def update_payout():
    try:
        db=get_connection()
        cur=db.cursor()

        query="""UPDATE payout_det
                 SET ename=%s,
                     bs_int=%s,
                     bn_int=%s,
                     pf_int=%s,
                     net=%s,
                     dcode=%s
                 WHERE ecode=%s"""

        cur.execute(query,(
            txt2.get(),
            txt3.get(),
            txt4.get(),
            txt5.get(),
            txt6.get(),
            dept.get(),
            txt1.get()
        ))

        db.commit()
        status.config(text="Record Updated",bg="lightblue")

    except Exception as e:
        status.config(text=e,bg="red")

    finally:
        cur.close()
        db.close()

# ---------- Delete ----------
def delete_payout():
    try:
        db=get_connection()
        cur=db.cursor()

        cur.execute("DELETE FROM payout_det WHERE ecode=%s",
                    (txt1.get(),))

        db.commit()

        status.config(text="Record Deleted",bg="pink")
        clear()

    except Exception as e:
        status.config(text=e,bg="red")

    finally:
        cur.close()
        db.close()

# ---------- Back ----------
def back():
    window.destroy()
    os.system("python dashboard.py")

# ---------- Buttons ----------
btn = Frame(window)
btn.pack(pady=10)

Button(btn,text="Add",bg="blue",fg="white",
       width=12,command=add_payout).grid(row=0,column=0,padx=15,pady=5)

Button(btn,text="Search",bg="green",fg="white",
       width=12,command=search_payout).grid(row=0,column=1,padx=15,pady=5)

Button(btn,text="Update",bg="orange",
       width=12,command=update_payout).grid(row=1,column=0,padx=15,pady=5)

Button(btn,text="Delete",bg="red",fg="white",
       width=12,command=delete_payout).grid(row=1,column=1,padx=15,pady=5)

Button(btn, text="Back",
       bg="gray", fg="white",
       width=12,
       command=back).grid(row=2, column=0, padx=15, pady=5)

Button(btn,text="Clear",
       width=12,command=clear).grid(row=2,column=1,pady=5)

window.mainloop()
