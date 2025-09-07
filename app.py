# Import Required modules
import os
import appOnDB
# import mysql.connector
from customtkinter import *
import sqlite3
from tkinter import messagebox
from PIL import ImageTk, Image

# Setup the main window
set_appearance_mode("System")
set_default_color_theme("dark-blue")
# set_default_color_theme("dark-blue")


os.chdir(os.path.dirname(os.path.abspath(__file__)))

db = sqlite3.connect("./DB/app.db")
# db = mysql.connector.connect(
#     host =  "localhost",
#     user = "root",
#     passwd = "01205411844a",
#     database = ""
# )

# Setting up the cursor
cr = db.cursor()


# Font defination 
font_1 = ("Oswald", 20 , "bold")
font_3 = ("Oswald",12, "bold")
font_2 = ("Oswald", 16 , "bold")

def submit(name, passwd):
    appOnDB.joining.receive(name,passwd)


def close():
    msg2 = messagebox.askyesno(title="Quit!" , message = "Do you really wanna Quit!")
    if msg2 == 1:
        root.destroy()


def login(e):
    uname = entry_1.get().capitalize().strip()
    upass = entry_2.get()
    cr.execute(
        f"select password from users where name = '{uname}'")
    log = cr.fetchone()
    if log != None:
        if upass == log[0]:
            submit(uname,upass)
            root.destroy()
            # main = CTk()
            # main.geometry("1200x900")
            # main.minsize(1200,900)
            # main.after(0 , lambda:main.state("zoomed"))
            appOnDB.joining()
            
        else:
            messagebox.showerror(title = "Error" , message= "Invalid Username or Password")
    else:
        messagebox.showerror(title = "Error" , message= "Invalid Username or Password")

    

#Define the main window
if __name__ == "__main__":

    root = CTk()
    root.title("Login")
    width = 600
    height = 600
    root.geometry(f"{width}x{height}+{600}+{200}")
    root.configure(fg_color = "#000")
    image_main = CTkImage(Image.open("./imgs/mainimg.jpg"),size=(350,80
                                                                 ))
    frame_img = CTkLabel(master=root , image = image_main, text="")
    frame_main = CTkFrame(master = root , width=320 , height=360, corner_radius=15, fg_color="#080808")
    frame_main.place(relx = .5 , rely = .5, anchor = CENTER)
    frame_img.pack(side = TOP , fill= BOTH, pady = 20)


    
    # frame_img.

    l2 = CTkLabel(master= frame_main , font=("Time New Roman", 20) , text="Log into your account")
    l2.place(x = 60 , y = 45, anchor = W)

    entry_1 = CTkEntry(master = frame_main ,width= 220, placeholder_text="Username", font= font_3, )
    entry_1.place(x = 50 , y = 105)

    entry_2 = CTkEntry(master = frame_main ,width= 220, placeholder_text="Password", font= font_3, show="*")
    entry_2.place(x = 50 , y = 145)

    Button_1 = CTkButton(frame_main,width=50, text="Login", command = lambda:login(1), corner_radius=3)
    Button_1.place(x = 180 , y = 200)
    Button_1._hover_color = "#0BC47B"
    entry_2.bind("<Return>", login)

    Button_2 = CTkButton(frame_main,width=50, text="Exit", command = close, corner_radius=3)
    Button_2.place(x = 80 , y = 200)
    Button_2._hover_color = "#C4350B"

    root.mainloop()

    
