from tkinter import *
import tkinter as tk
import os #operating sys
import sys
from PIL import ImageTk,Image
root=tk.Tk()
root.geometry('1110x600+100+100')
root.title('Employee Mgt system')
root.configure(bg='white')
root.state('zoomed')
lb=tk.Label(root, text='Employee Management system',font='Cookie 18',bg='#8207f5', fg='white').pack(fill='both')
lb3=tk.Label(root, text='Welcome! - Employee Dashboard',font='Baloo 18',bg='green', fg='white').pack(fill='both')

img = ImageTk.PhotoImage(Image.open("emp.png"))
lbi=tk.Label(root, image=img).pack()

def call1():
    root.destroy()
    os.system("insert11.py")
b3=tk.Button(root, text='Employee Details', command=call1,bg='blue', fg='white', font='sans 14',height=2, width=25)
b3.pack(side=LEFT)

def call2():
    root.destroy()
    os.system("insert13.py")
b4=tk.Button(root, text='department Details', command=call2,bg='khaki', fg='red', font='sans 14',height=2, width=25)
b4.pack(side=LEFT)


def call3():
    root.destroy()
    os.system("inser12.py")

b5=tk.Button(root, text='Apply leave', command=call3,bg='pink', fg='blue', font='sans 14',height=2, width=25)
b5.pack(side=LEFT)

b6=tk.Button(root, text='Close Application', command=root.destroy,bg='red', fg='white',font='sans 14',height=2, width=25)
b6.pack(side=LEFT)
