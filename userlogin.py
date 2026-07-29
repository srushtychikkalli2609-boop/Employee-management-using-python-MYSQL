from tkinter import *
from tkinter import messagebox
import mysql.connector as sql
import subprocess   #to open another python file

window = Tk()
window.title("Login Form")
window.geometry("350x200")

Label(window, text="User Login", font=("Arial", 16, "bold"), bg="green", fg="white", width=30).grid(row=0, columnspan=2, pady=10)
Label(window, text="Username:", width=15).grid(row=1, column=0, pady=5)
Label(window, text="Password:", width=15).grid(row=2, column=0, pady=5)

txt_user = Entry(window, width=20)
txt_pass = Entry(window, width=20, show="*")

txt_user.grid(row=1, column=1)
txt_pass.grid(row=2, column=1)

#function
def login():
    username = txt_user.get()
    password = txt_pass.get()

    try:
        db = sql.connect(
            host="localhost",
            user="root",
            password="",
            database="emp_mgt"
        )
        cursor = db.cursor()

        query = "SELECT * FROM users WHERE username=%s AND password=%s"
        cursor.execute(query, (username, password))
        result = cursor.fetchone()

        if result:
            messagebox.showinfo("Success", "Login Successful!")

            window.destroy()  # close login window

            # Open employee form
            import Dashboard as d
            #subprocess.run(["python", "insertmysql4.py"])

        else:
            messagebox.showerror("Error", "Invalid Username or Password")

    except Exception as e:
        messagebox.showerror("Error", str(e))

    finally:
        if db.is_connected():
            cursor.close()
            db.close()

Button(window, text="Login", width=15, bg="blue", fg="white", command=login).grid(row=3, columnspan=2, pady=10)
window.mainloop()
