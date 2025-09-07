"""
The Main Window of The application wich has:
Adminstrative Section:
    1- Employee Window 
    2- Locker Window
"""

# Import required modeules Module
import sqlite3
import os
import customtkinter
# import tkinter
import tkinter as tk 
from tkinter import ttk
from tkinter import messagebox

import lockerwindowfile
import employeewindowfile
import casherWindowFile


from app import *
import time
from DBFunctions import *
import datetime as dt

# Change Current working dir
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Create database file
db = sqlite3.connect(r".\DB\app.db")

# Setting up the cursor
cr = db.cursor()
language= 'E'


def save_and_close():
    ''' Function to commit and close the Database '''
    db.commit()  # Save (commit) Changes in database
    print("The Database is saved and closed")  # close Database



# Font defination 
font_1= ("Oswald", 20 , "bold" )
font_big = ("OSwald" , 30 , "bold")
font_3= ("Oswald", 12 , "bold")
font_2= ("Oswald", 16 , "bold")
font_4 = ("Oswald", 15 , "bold")


main_color = "#9a1100"
secondary_color = "#0A0a0a"



# Font defination 
# font_1= ("Time New Roman", 20 , "bold" , "underline")
# font_3= ("Time New Roman", 12 , "bold")
# font_2= ("Time New Roman", 16 , "bold")
# font_4 = ("Time New Roman", 15 , "bold")



class joining():
    """ The class that creating the main window of the application """
    
    def __init__(self):
        """ Initialization Function of the class joining """
        super().__init__()

        self.root = customtkinter.CTk()
        self.root.tk.call("source", r".\Themes\azure.tcl")
        self.root.tk.call("set_theme", "dark")

        self.root.minsize(1200,900)

        self.root.title("REVBOY Exhaust")

        self.image = CTkImage(Image.open('./imgs/mainimg.jpg'),size=(900,200))
        self.root.configure(image = self.image )
        self.root.after(0, lambda:self.root.state('zoomed'))
        

     

       
        
        
                
        self.root.grid_rowconfigure((2) , weight = 2)
        self.root.grid_rowconfigure((3) , weight = 2)
        self.root.grid_rowconfigure((1) , weight = 1)
        self.root.grid_columnconfigure((0,1) , weight = 1)

        self.bgFrame1 = CTkFrame(self.root , fg_color="black")
        self.bgFrame1.place(relwidth = 1, relheight = 1, relx = 0 , rely = 0)

        self.imageLabel1 = CTkLabel(self.bgFrame1,text='', image=self.image)
        self.imageLabel1.place(relwidth = 1 , relheight = 1)

        self.f_frame = customtkinter.CTkFrame(self.root, height= 30)
        self.f_frame.grid(row = 0, column = 0 , columnspan = 2, padx = 20 , pady = (10,0), sticky = NSEW)
        self.f_frame.grid_columnconfigure(0,weight=1)


        # self.info_frame = customtkinter.CTkFrame(self.root)
        # self.info_frame.grid(row = 1,column = 1 , sticky = NSEW)

        self.buttonsFrame = customtkinter.CTkFrame(self.root, fg_color="#1f538d")
        self.buttonsFrame.grid(row = 1,column = 0,columnspan = 2, sticky = NSEW , padx = 20 , pady = 10)

        self.buttonsFrame.grid_columnconfigure((0,1) , weight=1)
        self.buttonsFrame.grid_rowconfigure(0, weight=1 )

        #------------------------Casher Frame---------------------
        
        self.bottomframe = customtkinter.CTkFrame(self.root  , fg_color="#1f538d")
        self.bottomframe.grid(row =3, column = 0,columnspan = 2,sticky = NSEW , padx= 20)
        self.bottomframe.grid_rowconfigure(0 , weight=1)
        self.bottomframe.grid_columnconfigure((0,1) , weight=1)

        # self.imageFrame = CTkFrame(self.root)
        # self.imageFrame.place(x= 0 , y = 0 , relwidth = 1 , relheight = 1)
        # self.frm_3 = customtkinter.CTkFrame(self.root , width= 1000)
        # self.frm_3.grid()
        

        self.transBtnArabic = CTkButton(self.f_frame, width=40, height=40, text="ع" , corner_radius=0, bg_color="Black", font=font_2,fg_color="black" , command=lambda: onArabicBtnClicked(self,value="ع") )
        self.transBtnEnglish = CTkButton(self.f_frame, width=40, height=40 , text= 'E', corner_radius=0 , bg_color="#AAA", font=font_2,fg_color="#AAA" ,command=lambda: onArabicBtnClicked(self,value="E"))

        self.main_label = customtkinter.CTkLabel(self.f_frame , text= "REVBOY Exhaust" , font=font_1, fg_color=main_color, corner_radius=5)
        self.main_label.grid(row = 0 , column = 0, sticky = "NSEW")

        self.transBtnArabic.grid(row = 0 , column = 1, padx = (1,0)) 
        self.transBtnEnglish.grid(row = 0 , column = 2, sticky = "NSEW") 


        self.locker_image = customtkinter.CTkImage(Image.open("./imgs/Locker.png"),size=(250,220))
        self.employee_image = customtkinter.CTkImage(Image.open("./imgs/Employee2.png"),size=(180,180))
        self.casher_image = CTkImage(Image.open("./imgs/casherBtnImg.png"), size=(230,220))
        self.calendarImage = CTkImage(Image.open('./imgs/calendar1.png'), size=(200,190))

        self.btn_locker = customtkinter.CTkButton(self.buttonsFrame, fg_color="transparent",text="Storehouse",font = font_big , image=self.locker_image, command= self.on_locker_button_clicked, compound= "top", corner_radius= 3 )
        self.btn_locker.grid(row = 0 , column = 0, sticky = NSEW)

        
        self.casherBtn = customtkinter.CTkButton(self.buttonsFrame, text="Casher" ,font=font_big,fg_color="transparent", image=self.casher_image ,command= self.on_casher_button_clicked, compound= TOP, corner_radius=3)
        self.casherBtn.grid(row = 0 , column = 1, sticky = NSEW )

        self.btn_Employee = customtkinter.CTkButton(self.bottomframe , font = font_big, text="Employees", image=self.employee_image, command= self.on_employee_button_clicked, compound= "top",corner_radius= 3)
        self.btn_Employee.grid(row = 0 , column = 0, sticky = NSEW)

        self.btn_Calendar = customtkinter.CTkButton(self.bottomframe , font = font_big, text="Calendar", image=self.calendarImage, command= self.on_employee_button_clicked, compound= "top",corner_radius= 3)
        self.btn_Calendar.grid(row = 0 , column = 1, sticky = NSEW)

        # self.casher_lbl = customtkinter.CTkLabel(self.casher_lbl_frame, corner_radius=5 ,font=font_1, fg_color=main_color, text="Casher Section", text_color=secondary_color)
        # self.casher_lbl.grid(row = 0 , column = 0 , ipadx = 500, padx = 5,pady =5, columnspan = 8)

        


        self.root.protocol("WM_DELETE_WINDOW",self.close)

        self.root.mainloop()

    def close(self):
        """ This Function ends the program after clicking "Yes" option"""
        msg = messagebox.askyesno(title= "Quit",message="Do you really Want To Exit?")
        if msg == 1 :
            self.root.destroy()

# Option Functions defination
    def receive(name,passwd):
        """ Function that receive the name and password from the login window """
        global uname
        global upass
        uname = name
        upass = passwd 
        return uname, upass 
    
    def fetch_role(self):
        """ Function that fetch the role of the user by his name """
        global role
        cr.execute(f"SELECT Admin FROM users where name = '{uname}'")
        role = cr.fetchone() 
        
    def on_employee_button_clicked(self):
        """
        The Function that opens employee window when employee button is clicked
        But, if The user don't have role to open it, it won't
        """
        # self.fetch_role()
        # if role[0] == "admin":
        self.root.withdraw()
        employeewindowfile.empolyeeWindow.on_exit_recieve(self,self.root)
        employeewindowfile.empolyeeWindow(self.root, language = language)
        # else:
        #     messagebox.showerror(title="Error", message= "You are not an Admin")

    def on_locker_button_clicked(self):
        """
        The Function that opens locker window when employee button is clicked.
        But, if The user don't have role to open it, it won't
        """
        # self.fetch_role()
        # if role[0] == "admin" or role[0] == "casher":
        self.root.withdraw()
        lockerwindowfile.lockerWindow.on_exit_recieve(self,self.root)
        lockerwindowfile.lockerWindow(self.root , language=language)
        
        # else:
            # messagebox.showerror(title="Error", message= "You are not an Admin or casher")

    def on_casher_button_clicked(self):
        """
        This Function that opens the casher window 
        """

        self.root.withdraw()
        casherWindowFile.casherWindow.on_exit_recieve(self,self.root)
        casherWindowFile.casherWindow(self.root, language= language)

    def restore(self, root):
        """ Function that restores root window after closing any toplevel window i.e:(Employee Window)"""
        self.root = root
        self.root.deiconify()

    def changeLanguage(self,value):
        if value == 'ع':
            self.btn_Employee.configure(text = "العمال") 
            self.btn_Calendar.configure(text = "الحجوزات") 
            self.btn_locker.configure(text = "المخزن")
            self.casherBtn.configure(text = "الكاشير")
            self.transBtnArabic.configure(fg_color = "#AAA")
            self.transBtnEnglish.configure(fg_color = "black" )
        else:
            self.btn_Employee.configure(text = "Employee") 
            self.btn_Calendar.configure(text = "Calendar") 
            self.btn_locker.configure(text = "Storehouse")
            self.casherBtn.configure(text = "Casher")
            self.transBtnArabic.configure(fg_color = "black")
            self.transBtnEnglish.configure(fg_color = "#AAA")


        


    # def changeLanguage(self,value):
    #     print(value)
    #     if value == 'ع':
    #         self.add_button.configure(text = "اضافة") 
    #         self.remove_button.configure(text = "حذف") 
    #         self.update_button.configure(text = "تعديل")
    #         self.search_button.configure(text = "بحث")
    #         self.search_rmv_button.configure(text = "الحذف من قاعدة البيانات")
    #         self.Apply_button.configure(text = "تطبيق" )
            

    #     else:
    #         self.add_button.configure(text = "Add") 
    #         self.remove_button.configure(text = "Remove") 
    #         self.update_button.configure(text = "Update")
    #         self.search_button.configure(text = "Search")
    #         self.search_rmv_button.configure(text = "Remove from database")
    #         self.Apply_button.configure(text = "Apply" )


        

def onArabicBtnClicked (self,value):
    joining.changeLanguage(self = self,value=value)
    global language
    language = value
    
if __name__ == "__main__":


    main = joining()
    

    
    