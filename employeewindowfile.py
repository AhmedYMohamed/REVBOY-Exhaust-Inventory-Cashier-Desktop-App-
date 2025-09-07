import sqlite3
import os

# import tkinter
import datetime as dt

import customtkinter
from tkinter import ttk
from tkinter import messagebox
from app import *
import appOnDB
from DBFunctions import *








class empolyeeWindow(customtkinter.CTkToplevel):
    """ Top Level window (Employee Window) 'Only Admins are allowed'"""
    def __init__(self,master, language = "E"):

        """Initialization Function For the Class (Window Design)"""
        super().__init__(master)

        self.geometry("1200x900")
        self.state("zoomed")
        
        self.title("Employee")
        self.grid_columnconfigure(0 , weight=1)
        self.grid_rowconfigure(0 , weight=1)
        self.main_frame = customtkinter.CTkFrame(self)
        self.main_frame.grid(sticky = "SWNE")
        
        # Frames of griding
        self.frame_btn = customtkinter.CTkFrame(self.main_frame, fg_color="transparent")
        self.frame_btn.grid_rowconfigure(0 , weight= 1)

        self.text_box_frame = customtkinter.CTkFrame(self.main_frame, fg_color="transparent")
        self.text_box_frame.grid_rowconfigure(1, weight = 1)

        # Creating Buttons
        self.rmov_btn  = customtkinter.CTkButton(self.frame_btn , text= "Remove" , corner_radius=5, height= 40,command= self.on_remove_button_clicked)
        self.add_btn   = customtkinter.CTkButton(self.frame_btn , text= "Add" , corner_radius=5, height= 40 ,  command= self.on_add_button_clicked)
        self.srch_btn  = customtkinter.CTkButton(self.frame_btn , text= "Search" , corner_radius=5, height= 40,command= self.on_search_button_clicked)
        self.apply_btn = customtkinter.CTkButton(self.frame_btn , text= "Apply" , corner_radius=5, height= 40, command= self.on_apply_button_clicked)

        # Creating Entry Boxes
        self.text_box  = customtkinter.CTkEntry(self.text_box_frame, text_color="white", width=500 , height= 40, placeholder_text="Search By Full Name ")
        self.text_box0 = customtkinter.CTkEntry(self.text_box_frame, text_color='White', width=180 , height= 40, placeholder_text="ID")
        self.text_box1 = customtkinter.CTkEntry(self.text_box_frame, text_color='White', width=180 , height= 40, placeholder_text="Username")
        self.text_box2 = customtkinter.CTkEntry(self.text_box_frame, text_color='White', width=180 , height= 40, placeholder_text="Address" ,)
        self.btn_img  = customtkinter.CTkButton(self.text_box_frame,  text_color ='lightgray' , width= 180, height= 40, text="Image" , fg_color=  "#343638", border_color="#565B5E" , border_width=2 , command= self.on_image_button_clicked)
        self.text_box4 = customtkinter.CTkEntry(self.text_box_frame, text_color='White', width=180 , height= 40, placeholder_text="Role")
        self.text_box5 = customtkinter.CTkEntry(self.text_box_frame, text_color='White', width=180 , height= 40, placeholder_text="Sallery")

        # Heading label
        self.label = customtkinter.CTkLabel(self.main_frame,fg_color = "#00337C", text_color="Silver" , height = 80 , font = ("Time New Roman" , 30 , "bold"), text= "Employee")
        
        # Defining Employee treeview
        column_names = ("full_name" ,"image","address", "role" , "sallery")
        self.tree_view = ttk.Treeview(self.main_frame,height=25)
        
        self.tree_view.configure(columns= column_names)
        self.tree_view.heading("#0" , text="ID")
        self.tree_view.heading("full_name" , text="Full Name")
        self.tree_view.heading("image" , text="Image")
        self.tree_view.heading("address" , text="Address")
        self.tree_view.heading("role" , text="Role")
        self.tree_view.heading("sallery" , text="Sallery")
        

        # Frame grid
        self.frame_btn.grid(row = 4 , column = 0 , columnspan = 4)
        self.text_box_frame.grid(row = 1, rowspan = 2, column = 0, columnspan = 4 , pady= (20,10))
        self.label.grid(sticky = "WE",row = 0 , column = 0, columnspan = 4)

        # Entry Alligment
        self.text_box.grid(row = 0 , column = 0 , columnspan = 6, pady = 10)
        self.text_box0.grid(row = 1 , column = 0 , padx = 5 , pady = 5)
        self.text_box1.grid(row = 1 , column = 1 , padx = 5 , pady = 5)
        self.text_box2.grid(row = 1 , column = 3 , padx = 5 , pady = 5)
        self.btn_img.grid(row = 1 , column = 2 , padx = 5 , pady = 5)
        self.text_box4.grid(row = 1 , column = 4 , padx = 5 , pady = 5)
        self.text_box5.grid(row = 1 , column = 5 , padx = 5 , pady = 5)

        # Button Alignment 
        self.add_btn.grid(row = 0 , column = 0, sticky = "NESW", padx = 10 , pady = 10)
        self.apply_btn.grid(row = 0 , column = 1, sticky = "NESW", padx = 10 , pady = 10)
        self.srch_btn.grid(row = 0 , column = 2, sticky = "NESW", padx = 10 , pady = 10)
        self.rmov_btn.grid(row = 0 , column = 3, sticky = "NESW", padx = 10 , pady = 10)

        # self.add_btn.grid(row = 2 , column = 2, pady = (100,0))
        # self.srch_btn.grid(row = 4 , column = 2)
        # self.apply_btn.grid(sticky = "N",row = 1 , column = 3, pady = (100,0))
        # self.rmov_btn.grid(row = 4 , column = 3, padx = (5,0))

    
        # self.text_box.grid(row = 2 , column = 0,columnspan = 2, pady = (100,0), padx = (20,0))
        self.tree_view.grid(row = 3 , column= 0, padx=5 , columnspan=4, pady=(20 , 20))

        self.protocol("WM_DELETE_WINDOW",self.close)

    def close(self):
        """Function to close the window (Locker)"""
        msg = messagebox.askyesno(message="Do you want to close the app ?")
        if msg == 1:
            self.withdraw()
            appOnDB.joining.restore(self, main_root)
            self.root.after(0 ,lambda : self.root.state("zoomed"))
        
                    

    def on_exit_recieve(self, root):
        """Function that returns the master again after closing the toplevel window"""
        global main_root
        main_root = root
        

    def on_add_button_clicked(self):
        
        print("ADD BUTTON CLICKED")

    def on_search_button_clicked(self):
        print("SEARCH BUTTON CLICKED")
        

    def on_apply_button_clicked(self):
        print("APPLY BUTTON CLICKED")
        

    def on_remove_button_clicked(self):
        print("REMOVE BUTTON CLICKED")
        
    
    def on_image_button_clicked(self):
        print("IMAGE BUTTON CLICKED")