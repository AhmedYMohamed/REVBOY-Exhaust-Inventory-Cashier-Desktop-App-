import sqlite3
import os

# import tkinter
import datetime as dt

import customtkinter
from tkinter import ttk
from tkinter import messagebox
from app import *
import appOnDB
import threading
from DBFunctions import *



class lockerWindow(customtkinter.CTkToplevel):
    """ Top level window (Locker Window) 'Only Admins and cashers are allowed'"""

    
    def __init__(self, master , language = "E"):
        super().__init__(master)

        self.geometry("1300x1100")
        self.minsize(1300,1100)
        self.state("zoomed")
        self.grid_columnconfigure(1 , weight=1)
        self.grid_rowconfigure(1 , weight = 1)

        
        self.language = language
        #local variables
        

        self.date = dt.datetime.now()
        
        # self.grid_rowconfigure((0,1,2,4) , weight=0)
        # self.grid_rowconfigure(3 , weight=1)

        
        # Main Frame Of LockerWindow
        self.main_label_frame = customtkinter.CTkFrame(self)
        self.main_label_frame.grid(row = 0, column = 1 , sticky = "NEWS")    

        # Sidebar Frame of Locker Window
        self.sidebar_frame = customtkinter.CTkFrame(self)
        self.sidebar_frame.grid(row = 0 , column = 0 , sticky = "NSW" , rowspan = 2)
        
        # Switchable Frame

        
        self.exportMainFrame = CTkFrame(master=self)
        
        self.importMainFrame = CTkFrame(master=self)
        self.materialMainFrame = CTkFrame(self)
        self.customersMainFrame = CTkFrame(self)
        self.inventoryFrame = CTkFrame(self)

        # Export Menu Frames 
        self.export_mainwindow_frame = customtkinter.CTkFrame(self.exportMainFrame)
        self.export_btns_frame = customtkinter.CTkFrame(self.exportMainFrame)
        
        



        # Lables of The main window
        self.main_label = customtkinter.CTkLabel(self.main_label_frame, text="Locker Window", fg_color="#3C84AB", font=font_1, text_color="black", height=42*2)
        self.main_label.pack(fill = BOTH , expand = True)
    
        self.sidebar_lbl = customtkinter.CTkLabel(self.sidebar_frame, fg_color="#85CDFD", text="Options", font=font_2, text_color="black",height=42*2)
        self.sidebar_lbl.grid(row = 0 , column = 0, sticky = "NWES")

        # Creation of Button of Sidebar
        
        self.Material_button_image = customtkinter.CTkImage(Image.open("./imgs/bar.png"), size=(50,50))
        self.Materual_button = customtkinter.CTkButton(self.sidebar_frame,font=font_1,image=self.Material_button_image, fg_color="transparent", hover_color="#DEFCF9",
                                                    text="Material", text_color="white", width=200, height=80,compound= RIGHT,command=self.on_Material_btn_clicked)
        self.Materual_button.grid(row = 1, column = 0 , sticky = "NSEW")
        
        self.Export_button_image = customtkinter.CTkImage(Image.open("./imgs/export1.png"), size=(45,40))
        self.Export_button = customtkinter.CTkButton(self.sidebar_frame,font=font_1,image=self.Export_button_image, fg_color="transparent",hover_color="#DEFCF9",
                                                    text="Export", text_color="white", width=200, height=80,compound= RIGHT, command = self.on_export_btn_clicked)
        self.Export_button.grid(row = 3, column = 0 , sticky = "NEWS")

        self.import_button_image = customtkinter.CTkImage(Image.open("./imgs/import1.png"), size=(45,40))
        self.import_button = customtkinter.CTkButton(self.sidebar_frame,font=font_1,image=self.import_button_image, fg_color="transparent",hover_color="#DEFCF9",
                                                    text="Import", text_color="white", width=200, height=80,compound= RIGHT, command= self.on_import_btn_clicked)
        self.import_button.grid(row = 2, column = 0 , sticky = "NEWS")

        self.Customer_button_image = customtkinter.CTkImage(Image.open("./imgs/Customers1.png"), size=(50,50))
        self.Customer_button = customtkinter.CTkButton(self.sidebar_frame,font=font_1,image=self.Customer_button_image, fg_color="transparent", hover_color="#DEFCF9",
                                                    text="Customers", text_color="white", width=200, height=80,compound= RIGHT, command=self.onCustomersClicked)
        self.Customer_button.grid(row = 4, column = 0 , sticky = "NSEW")
        
        self.Inventory_button_image = customtkinter.CTkImage(Image.open("./imgs/cash.png"), size=(50,50))
        self.Inventory_button = customtkinter.CTkButton(self.sidebar_frame,font=font_1,image=self.Inventory_button_image, fg_color="transparent", hover_color="#DEFCF9",
                                                    text="Inventory", text_color="white", width=200, height=80,compound= RIGHT, command=self.onInventoryClicked)
        self.Inventory_button.grid(row = 5, column = 0 , sticky = "NSEW")
   
        threading.Thread(target=self.on_import_btn_clicked).start()
        if language == "ع":
            self.import_button.configure(text = "الواردات", font = font_1)
            self.Export_button.configure(text = "الصادرات", font = font_1)
            self.main_label.configure(text = "قائمة المخزن", font = font_1)
            self.sidebar_lbl.configure(text = "خيارات", font = font_1)
        self.on_Material_btn_clicked()
        # On Close Function caller                                                            
        self.protocol("WM_DELETE_WINDOW",self.close)

    def close(self):
        """Function to close the window (Locker)"""
        self.withdraw()
        appOnDB.joining.restore(self, main_root)
        self.root.after(0 ,lambda : self.root.state("zoomed"))
    
    def on_exit_recieve(self, root):
        """ Recieves the parent window of the lockerwindow """
        global main_root
        main_root = root
    
    


        
# =================================================================== EXPORT SECTION ===============================================================================

    def on_export_btn_clicked(self):
        """ Export Menu Function """
        
        self.return_color()
        self.forgetframes() 

        style = ttk.Style()
        style.configure("Treeview", foreground="Black", background = "gray", font = font_3, height = 30)
        self.price = 0
        # Export  mainWindow Frame configuration 
        
        
        self.exportMainFrame.grid_rowconfigure(1,weight=1)
        self.exportMainFrame.grid_columnconfigure(1,weight=1)
        self.exportMainFrame.grid(row = 1 , column = 1 ,sticky = "NSEW")
        
        
        self.Export_button.configure(bg_color = "#DEFCF9" , text_color = "black")
        self.export_mainwindow_frame.grid(row = 1 , rowspan = 3, sticky = "NWES" , column = 1 , pady = (20,0) , padx = 10)
        self.export_mainwindow_frame.grid_columnconfigure(1 , weight= 1)
        self.export_mainwindow_frame.grid_columnconfigure(3 , weight= 1)
        self.export_mainwindow_frame.grid_columnconfigure(4 , weight= 1)
        self.export_mainwindow_frame.grid_rowconfigure(2 , weight= 1)
        

        
        # Export (Button Frame) configuration 
        self.export_btns_frame.grid(row = 4 , sticky = "NWES" , column = 1 , pady = 10 , padx = 10)
        self.export_btns_frame.grid_columnconfigure((0,1) , weight=1)
        self.export_menu_text = customtkinter.CTkLabel(self.export_mainwindow_frame, text="Exported Items", fg_color="#DEFCF9" , text_color="black", font= font_2)
        self.export_menu_text.grid(row = 0 , column = 0 ,columnspan = 5, sticky = "NEWS")
        
        # Export menu (Treeview) configuration 
        
        self.items_treeview = ttk.Treeview(self.export_mainwindow_frame)
        self.items_treeview['columns'] = [ "name" ,"quantity" , "price","date" ]
        # self.items_treeview.configure(font = font_1, fg_color = "black")
        self.items_treeview.column("#0" , width= 0, stretch= NO)
        self.items_treeview.column("quantity" , width= 100 , minwidth=30, stretch = Y)
        self.items_treeview.column("price" , width= 100 , minwidth=30, stretch = N)
        self.items_treeview.heading(column="name" , text="Name")
        self.items_treeview.heading(column="quantity" , text="Quantity")
        self.items_treeview.heading(column="price" , text="Price")
        self.items_treeview.heading(column="date" , text="Date")
        self.items_treeview.tag_configure('oddrow', background="lightblue")
        self.items_treeview.tag_configure('evenrow', background="white")
        self.items_treeview.grid(row = 1,rowspan = 2, column = 0,columnspan=5, sticky="NEWS")
        
        

        # Export menu Entry
        self.export_menu_option1_label = CTkLabel(self.export_mainwindow_frame,text="Year", font= font_1, width= 200)
        self.export_menu_option1_label.grid(row = 3 ,column = 0 , padx = (5,10), pady = 10)

        self.export_menu_option1_label = CTkLabel(self.export_mainwindow_frame,text="Month", font= font_1, width=200)
        self.export_menu_option1_label.grid(row = 3 ,column = 2 , padx = (5,10), pady = 10)

        self.export_menu_option1 = CTkOptionMenu(self.export_mainwindow_frame,values=['2024','2025',"2026",'2027','2028','2029','2030'])
        self.export_menu_option1.set(value=date.strftime("%Y"))
        self.export_menu_option1.grid(row = 3, column = 1 , sticky = "NEWS",padx = (5,10) , pady = 10)

        self.export_menu_option2 = CTkOptionMenu(self.export_mainwindow_frame,values=['1','2','3','4','5','6','7','8','9','10','11','12'])
        self.export_menu_option2.grid(row = 3, column = 3 , sticky = "NEWS",padx = (5,10) , pady = 10)
        self.export_menu_option2.set(value=date.strftime("%m"))

        # Export menu Search Button 
        self.export_menu_btn = customtkinter.CTkButton(self.export_mainwindow_frame , text = "Search", command=lambda: self.export_search_clicked(1))
        self.export_menu_btn.grid(row = 3, column = 4 , sticky = "NEWS",padx = 10 , pady = 10)
        
        # Total Price Label
        self.sales_lbl = customtkinter.CTkLabel(self.export_btns_frame, height = 30 , fg_color="#3C84AB" , text="Total price" , text_color="black" )
        self.sales_lbl.grid(row = 0 , column = 0 , sticky = "NESW")
        self.price_lbl = customtkinter.CTkLabel(self.export_btns_frame , height= 30 , fg_color="#85CDFD", text="0" , text_color= "black" ) 
        self.price_lbl.grid(row = 0 , column = 1 , sticky = "NWES")    
        searched = f"{self.export_menu_option1.get()}-{self.export_menu_option2.get()}"
        fetched = db.execute(f"""SELECT * FROM Export WHERE date BETWEEN '{searched}-0' AND '{searched}-31' """)

        self.count = 0
        for item in fetched: 
            self.price += item[2]
            if self.count %2:
                self.count+=1
                self.items_treeview.insert("","end", values=(item[0], item[1], item[2],item[3]), tags="evenrow")
            else:
                self.count-=1
                self.items_treeview.insert("","end", values=(item[0], item[1], item[2],item[3]), tags="oddrow")
    
        self.price_lbl.configure(text = f"{self.price}")
        if self.language == "ع":
            self.export_menu_text.configure(text= "الصادرات" , font = font_1)
            self.export_menu_btn.configure(text = "بحث", font = font_1)

            self.items_treeview.heading(column="name" , text="الاسم")
            self.items_treeview.heading(column="date" , text="الصنف")
            self.items_treeview.heading(column="quantity" , text="العدد")
            self.items_treeview.heading(column="price" , text="السعر")
        
# =============================================================== IMPORT SECTION ======================================================================
        
    def on_import_btn_clicked(self):

        self.return_color()
        self.forgetframes()

        style = ttk.Style()
        style.configure("Treeview", foreground="Black", background = "gray", font = font_3, height = 30)
        
        self.importMainFrame = customtkinter.CTkFrame(master=self, width=200, height=200)
        self.importMainFrame.grid(row = 1 , column = 1,  sticky = "NSEW")
        self.importMainFrame.grid_rowconfigure(5,weight=1)
        self.importMainFrame.grid_columnconfigure(1,weight=1)

        self.import_button.configure(bg_color = "#DEFCF9" , text_color = "black")



        # Import Menu Frames
        self.import_entry_frame = customtkinter.CTkFrame(self.importMainFrame)
        self.import_entry_label_frame = customtkinter.CTkFrame(self.importMainFrame)
        self.import_btns_frame = customtkinter.CTkFrame(self.importMainFrame)
        self.import_label_frame = customtkinter.CTkFrame(self.importMainFrame)
        self.import_treeview_frame = customtkinter.CTkFrame(self.importMainFrame)

        self.searchVar ="Category"
        # Main Import Menu Frames
        
        self.import_entry_frame.grid(row = 2 , column = 1 , sticky = "NEWS" , pady = (10,0), padx = 10)
        self.import_entry_frame.grid_columnconfigure((0,1,2,3,4) , weight=1)

        
        self.import_btns_frame.grid(row = 3 , column = 1 , sticky = "NEWS" , pady = (10,0), padx = 10)
        self.import_btns_frame.grid_columnconfigure((0,1,2,3) , weight=1)

        
        self.import_treeview_frame.grid(row = 5 , column = 1 , sticky = "NEWS" , pady = (10,0), padx = 10)
        self.import_treeview_frame.grid_columnconfigure(1, weight=1)
        self.import_treeview_frame.grid_rowconfigure(0 , weight=1)
        self.import_treeview_frame.grid_rowconfigure(3 , weight=3)

        #Import Menu Entries
        self.name_entry = CTkEntry(self.import_entry_frame, width= 50 , height= 15 , placeholder_text="Item's Name")
        self.category_entry = CTkEntry(self.import_entry_frame, width= 50 , height= 15 , placeholder_text="Item's Category")
        self.quantity_entry = customtkinter.CTkEntry(self.import_entry_frame, width= 50 , height= 15 , placeholder_text="Item's Quantity")
        self.cost_entry = customtkinter.CTkEntry(self.import_entry_frame, width= 50 , height= 15 , placeholder_text="Item's Cost")
        self.sell_entry = CTkEntry(self.import_entry_frame,width= 50 , height= 15 , placeholder_text="Item's Cost")
        
        
        self.import_entry_frame.bind("<Return>", lambda e : self.import_add_clicked(e))
        # self.name_entry.bind("<Return>", lambda e: self.import_add_clicked(e))
        # self.category_entry.bind("<Return>", lambda e: self.import_add_clicked(e))
        # self.quantity_entry.bind("<Return>", lambda e : self.import_add_clicked(e))
        # self.cost_entry.bind("<Return>", lambda e : self.import_add_clicked(e))
        # self.sell_entry.bind("<Return>", lambda e : self.import_add_clicked(e))
        self.after(50)
        # Import Menu Buttons
        self.add_button =  CTkButton(self.import_btns_frame, height= 30 , width= 50, text="Add", command= lambda e : self.import_add_clicked(e))
        self.remove_button =  CTkButton(self.import_btns_frame, height= 30 , width= 50, text="Remove", command=self.import_rmv_clicked)
        self.update_button =  CTkButton(self.import_btns_frame, height= 30 , width= 50, text="Update", command = self.import_update_clicked)
        self.apply_button =  CTkButton(self.import_btns_frame, height= 30 , width= 50, text="Apply", command= self.import_apply_clicked)

        self.search_button = CTkButton(self.import_treeview_frame, height= 30 , width= 200, text="Search", command= lambda e: self.SearchClicked(e,self.tableName.get(),self.searchOptionBtn.get(),self.search_entry.get()))
        self.search_entry = CTkEntry(self.import_treeview_frame, placeholder_text="Category")
        self.search_rmv_button = CTkButton(self.import_treeview_frame,text="Remove from database",width=200 , command=self.remove_from_DB)
        self.searchOptionBtn = CTkOptionMenu(self.import_treeview_frame, width= 200 , command= self.getVarValue)
        self.searchOptionBtn.configure(values= ["Category" , "Name", "Date"])
        self.searchOptionBtn.set('Category')
        
        self.tableName = CTkOptionMenu(self.import_entry_frame, values=["Material", "Equipments"], command= lambda e: self.SearchClicked(e, self.tableName.get(),"", ""))
        self.tableName.set("Material")
        
        

        self.name_entry_label = CTkLabel(self.import_entry_frame,text="Name")
        self.category_entry_label = CTkLabel(self.import_entry_frame,text="Category")
        self.quantity_entry_label = CTkLabel(self.import_entry_frame,text="Quantity")
        self.cost_entry_label = CTkLabel(self.import_entry_frame,text="Cost")
        self.sell_entry_label = CTkLabel(self.import_entry_frame,text="Price")
        
        

        # Import Menu Label
        # self.import_lbl = customtkinter.CTkLabel(self.import_label_frame, text=" Imported Items ", fg_color="#DEFCF9" , text_color="black" , font= font_1)
        
        # Import Menu TreeView
        column_names = ["name" , "category" , "quantity" , "cost", "Sell Price","date"]
        
        
        self.import_treeview = ttk.Treeview(self.import_treeview_frame)
        self.import_treeview.column("#0", width=0,stretch=NO)
        self.import_treeview.configure(column=column_names)
        self.import_treeview.heading(column="name" , text="Name")
        self.import_treeview.heading(column="category" , text="Category")
        self.import_treeview.heading(column="quantity" , text="Quantity")
        self.import_treeview.heading(column="cost" , text="Cost")
        self.import_treeview.heading(column="Sell Price" , text="Sell Price")
        self.import_treeview.heading(column="date", text="Date")
        # self.import_treeview.yview_scroll()
        self.import_treeview.tag_configure('oddrow', background="lightblue")
        self.import_treeview.tag_configure('evenrow', background="white")
        

        
        #============================Import TreeView 2===========================
        self.import_treeview_2_label = CTkLabel(self.import_treeview_frame, text="Imported Items", bg_color="#DEFCF9", text_color="black", font= font_1  )
        self.import_treeview_2 = ttk.Treeview(self.import_treeview_frame) 
        self.import_treeview_2.column("#0", width=0,stretch=NO)
        self.import_treeview_2.configure(column=column_names)
        self.import_treeview_2.heading(column="name" , text="Name")
        self.import_treeview_2.heading(column="category" , text="Category")
        self.import_treeview_2.heading(column="quantity" , text="Quantity")
        self.import_treeview_2.heading(column="Sell Price" , text="Sell Price")
        self.import_treeview_2.heading(column="cost" , text="Cost")
        self.import_treeview_2.heading(column="date", text="Date")

        # self.vsb = ttk.Scrollbar(self.import_treeview_frame, orient="vertical", command=self.import_treeview_2.yview)    
        
        self.import_treeview_2.tag_configure('oddrow', background="lightblue")
        self.import_treeview_2.tag_configure('evenrow', background="white")

        if self.language == "ع" :
            self.add_button.configure(text = "اضافة", font = font_1)
            self.remove_button.configure(text = "حذف", font = font_1)
            self.update_button.configure(text = "تعديل", font = font_1)
            self.search_button.configure(text = "بحث", font = font_1)
            self.search_rmv_button.configure(text = "الحذف من قاعد البيانات", font = font_1)
            self.apply_button.configure(text = "تطبيق", font = font_1)

            self.name_entry_label.configure(text=  "الاسم", font = font_1)
            self.category_entry_label.configure(text=  "الصنف", font = font_1)
            self.quantity_entry_label.configure(text=  "العدد", font = font_1)
            self.cost_entry_label.configure(text=  "التكلفة", font = font_1)

            self.import_treeview.heading(column="name" , text="الاسم")
            self.import_treeview.heading(column="category" , text="الصنف")
            self.import_treeview.heading(column="quantity" , text="العدد")
            self.import_treeview.heading(column="cost" , text="التكلفة")
            self.import_treeview.heading(column="date", text="التاريخ")
            
            self.import_treeview_2.heading(column="name" , text="الاسم")
            self.import_treeview_2.heading(column="category" , text="الصنف")
            self.import_treeview_2.heading(column="quantity" , text="العدد")
            self.import_treeview_2.heading(column="cost" , text="التكلفة")
            self.import_treeview_2.heading(column="date", text="التاريخ")

        #------------------------------Fetching Data----------------------------
        
        #-----------------------------------------------------------------------
        
        
        # -------------------- Grid of the import menu --------------------
        
        # Grid of Entries
        self.name_entry.grid(row = 2 , column = 0 , padx = 5, sticky = "NEWS")
        self.category_entry.grid(row = 2 , column = 1 , padx = 5, sticky = "NEWS")
        self.quantity_entry.grid(row = 2 , column = 2 , padx = 5, sticky = "NEWS")
        self.cost_entry.grid(row = 2 , column = 3 , padx = 5, sticky = "NEWS")
        self.sell_entry.grid(row =2 , column = 4, padx = 5, sticky = "NEWS")
        
        self.name_entry_label.grid(row = 1 , column = 0 , padx = 5, sticky = "NEWS")
        self.category_entry_label.grid(row = 1 , column = 1 , padx = 5, sticky = "NEWS")
        self.quantity_entry_label.grid(row = 1 , column = 2 , padx = 5, sticky = "NEWS")
        self.cost_entry_label.grid(row = 1 , column = 3 , padx = 5, sticky = "NEWS")
        self.sell_entry_label.grid(row = 1 , column = 4, padx = 5, sticky = "NEWS")

        self.tableName.grid( row = 0, sticky = "NSEW", column = 1 , columnspan = 3)
        
        # Grid of Buttons
        self.add_button.grid(row = 0 , column = 0 , padx = 10, sticky = "NEWS")
        self.remove_button.grid(row = 0 , column = 1 , padx = 10, sticky = "NEWS")
        self.update_button.grid(row = 0 , column = 2 , padx = 10, sticky = "NEWS")
        self.apply_button.grid(row = 0 , column = 3 , padx = 10, sticky = "NEWS")

        self.search_entry.grid(row= 2 , column = 1 , sticky = "NSEW" , pady = (0,10))
        self.search_button.grid(row =2 , column = 2, padx = 10, sticky = "NSEW",pady = (0,10))
        self.search_rmv_button.grid(row = 2 , column = 3 , padx = 10 , sticky = NSEW ,pady = (0,10))
        self.searchOptionBtn.grid(row = 2 , column = 0 , padx = 10, sticky = NSEW , pady = (0,10))
        # Grid of label
        # self.import_lbl.grid(row = 0 , column = 0 , sticky = "NEWS" , ipady = 20 , pady = 5)
        
        # Grid of TreeView

        self.import_treeview_2_label.grid(row = 1 , column = 0 , columnspan = 4 , sticky= "NSEW", pady = 10)
        self.import_treeview.grid(row = 0 , column = 0 ,columnspan=4, sticky="NEWS" ,)
        self.import_treeview_2.grid(row = 3 , column= 0 , columnspan=4, sticky="NSWE" ,)
        # self.vsb.grid(row = 3, column = 3 ,sticky="NS")

        #Bind Tree View
        self.import_treeview.bind("<ButtonRelease-1>", self.select_record)
        self.search_entry.bind("<Return>",lambda e: self.SearchClicked(e,self.tableName.get(),self.searchOptionBtn.get(),self.search_entry.get()))
        # Data Base Funcitons for the import Section 
        
        self.count = 0
        
            
        self.SearchClicked(1,"Material", '', '')
         
    
        
    def export_search_clicked(self,e):
        self.items_treeview.delete(*self.items_treeview.get_children())
        search = f"{self.export_menu_option1.get()}-{self.export_menu_option2.get()}"

        fetched = db.execute(f"""SELECT * FROM Export WHERE date BETWEEN '{search}-0' AND '{search}-31' """)
        self.count = 0
        self.price = 0 
        for item in fetched:  
            self.price += item[2]
            self.count += 1
            if self.count % 2 :
                self.items_treeview.insert("","end" ,values=(item[0],item[1],item[2],item[3]), tags="evenrow")
            else:
                self.items_treeview.insert("","end" ,values=(item[0],item[1],item[2],item[3]), tags="oddrow")
        self.price_lbl.configure(text = self.price)

    # Apply New Frames
    
# ===========================================================  Material Section =================================================================
    def on_Material_btn_clicked(self):
            
            self.return_color()
            self.forgetframes()

            style = ttk.Style()
            style.configure("Treeview", foreground="Black", background = "gray", font = font_3, height = 30)
            # self.mainFrame.grid_rowconfigure((0) , weight=1)
            self.materialMainFrame.grid_rowconfigure(0, weight=1)
            self.materialMainFrame.grid_columnconfigure(0, weight=1)
            self.materialMainFrame.grid(row = 1 , column = 1 , sticky=  "NSEW")
            self.Materual_button.configure(bg_color = "#DEFCF9", text_color = "black")

            #============================ Window Components =============================

            self.mainFrameMaterial = CTkFrame(self.materialMainFrame , fg_color= "transparent")
            self.materialBtnFrame = CTkFrame(self.mainFrameMaterial, fg_color="transparent")
            
            self.materialLabel = CTkLabel(self.mainFrameMaterial,fg_color="#DEFCF9", text="Material in Storehouse",compound=CENTER,corner_radius=3,font=font_1 ,text_color="Black")

            columnnames = ["Name","Category","Quantity", "Cost","Sell"]
            self.materialTreeView = ttk.Treeview(self.mainFrameMaterial)
            self.materialTreeView.configure(column=columnnames )
            self.materialTreeView.column("#0", width=0,stretch=NO)
            self.materialTreeView.column("Category", width=200,stretch=NO)
            self.materialTreeView.column("Quantity", width=200,stretch=NO)
            self.materialTreeView.column("Cost", width=200,stretch=NO)
            self.materialTreeView.column("Sell", width=200,stretch=NO)
            self.materialTreeView.heading("Name", text = "Name")
            self.materialTreeView.heading("Category", text = "Category")
            self.materialTreeView.heading("Quantity", text = "Quantity")
            self.materialTreeView.heading("Cost", text = "Cost")
            self.materialTreeView.heading("Sell", text = "Price")
            
            self.materialTreeView.tag_configure('oddrow', background="lightblue")
            self.materialTreeView.tag_configure('evenrow', background="white")
            
            
            self.materialRemoveBtn = CTkButton(self.materialBtnFrame,width=200,font=font_1, text="REMOVE !!!", fg_color= appOnDB.main_color, hover_color="#440011", command=self.materialRemoveClicked)
            self.materialUpdateBtn = CTkButton(self.materialBtnFrame,width=200,font=font_1, text="Update", command=self.materialUpdateClicked)
            self.materialSearchBtn = CTkButton(self.materialBtnFrame,width=200,font= font_1,text="Search" ,command=lambda: self.SearchClicked(1,"Locker","Category", self.materialUpdateEntry.get()))
            # command= lambda: self.SearchClicked("Locker","Category",f"{self.materialUpdateEntry.get()}",1)
            self.materialUpdateEntry= CTkEntry(self.materialBtnFrame, placeholder_text="Cost")

            #==============================  Grid System =====================================

            self.mainFrameMaterial.grid(row = 0, column = 0,sticky = "NSEW" , padx = 10 , pady= 10)
            self.mainFrameMaterial.grid_columnconfigure((0,1,2,3) , weight=1)
            self.mainFrameMaterial.grid_rowconfigure(1 , weight=1)
        
            self.materialBtnFrame.grid(row = 2,column = 0 ,columnspan = 4, sticky = "NSEW" , pady = 10)
            self.materialBtnFrame.grid_columnconfigure(0, weight=1)

            self.materialLabel.grid(row = 0 , column = 0 , columnspan = 4, sticky="NSEW")
            self.materialTreeView.grid(row = 1 , column= 0 , columnspan= 4, sticky="NSEW")
            
            
            self.materialRemoveBtn.grid(row = 0 , column = 3  , padx = 5)
            self.materialUpdateBtn.grid(row = 0 , column = 2  , padx = 5)
            self.materialUpdateEntry.grid(row = 0 , column = 0 , padx = 5, sticky = "NSEW")
            self.materialSearchBtn.grid(row = 0 , column = 1 , padx = 5)
            
            #============================== All Functions ====================================


            self.SearchClicked(1,"Locker", '', '')
            
            self.materialUpdateEntry.bind("<Return>", lambda e : self.SearchClicked(e,"Locker","Category",self.materialUpdateEntry.get()))
            
    
                        

  
        
#============================================================== Customers Section ===========================================================================

    def onCustomersClicked(self):
        self.forgetframes()
        self.return_color()
        
        self.Customer_button.configure(bg_color = "#DEFCF9", text_color = "black")
        columnnames = ["Name" , "Car", "Phone", "Payment","Amount","Date"]

        

        
        self.customerMainLabel = CTkLabel(self.customersMainFrame, text="Customers Table", fg_color="#DEFCF9",text_color="black", anchor=CENTER,font=font_1,corner_radius=3, height=40)
        
        self.customerTreeview = ttk.Treeview(self.customersMainFrame)
        self.customerTreeview.configure(columns=columnnames)
        self.customerTreeview.column("#0", width=0,stretch=NO)
        self.customerTreeview.heading("Name",text="Name")
        self.customerTreeview.heading("Car",text="Car")
        self.customerTreeview.heading("Phone",text="Phone")
        self.customerTreeview.heading("Payment",text="Payment")
        self.customerTreeview.heading("Amount",text="Amount")
        self.customerTreeview.heading("Date", text="Date")
        self.customerTreeview.tag_configure("oddrow", background="White")
        self.customerTreeview.tag_configure("evenrow", background="Lightblue")


        self.customerNameLabel = CTkLabel(self.customersMainFrame, text= "Name", anchor=CENTER,font=appOnDB.font_1, text_color="White")
        self.customerNameEntry = CTkEntry(self.customersMainFrame)
         
        # self.customerPhoneLabel = CTkLabel(self.customersMainFrame, text= "Phone", anchor=CENTER,)
        # self.customerPhoneEntry = CTkEntry(self.customersMainFrame)
        
        self.customerSearchBtn = CTkButton(self.customersMainFrame, text="Search", command= lambda: self.SearchClicked(1,"Customers", "Name" ,self.customerNameEntry.get()), width=150)
        
        #-------------------------------------------- Customers Grid System -----------------------------------------------------------------------------------------
        
        self.customersMainFrame.grid(row = 1 , column = 1 , sticky = "NSEW")
        self.customersMainFrame.grid_columnconfigure(0, weight=1)
        self.customersMainFrame.grid_rowconfigure(1, weight=1)

        self.customerMainLabel.grid(row = 0 , column= 0 , columnspan=2 , sticky="NSEW" , padx=10, pady=(10,3))
        
        self.customerTreeview.grid(row = 1 , column= 0,columnspan=2, sticky="NSEW", padx=10, pady=10)
        
        self.customerNameLabel.grid(row = 2 , column = 0 , sticky = "NSEW")
        self.customerNameEntry.grid(row = 3 , column = 0 , sticky = "NSEW")
        self.customerSearchBtn.grid(row = 2 , column = 1 , sticky = "NSEW", rowspan = 2 ,padx = 10)

        self.SearchClicked(1,"Customers", '' ,'')


#-------------------------------------------- Inventory Window --------------------------------------------------

    def onInventoryClicked(self):
        self.forgetframes()
        self.return_color()
        
        time = date.today()
        self.Inventory_button.configure(bg_color = "#DEFCF9", text_color = "black")
        self.inventoryMainFrame = CTkFrame(self.inventoryFrame)
        self.inventoryFrame.grid(row = 1 , column = 1 , sticky = "NSEW")
        self.inventoryFrame.grid_rowconfigure((1,2,3,4),weight=1)
        self.inventoryFrame.grid_columnconfigure(1, weight=1)
        
        self.optionMenuFrame = CTkFrame(self.inventoryFrame)
        
        self.yearOption = CTkOptionMenu(self.optionMenuFrame,values=["2024","2025","2026","2027","2028","2029","2030"], height=100,font=font_1)
        self.yearOption.set(time.year)
        self.yearOptionLabel = CTkLabel(self.optionMenuFrame,text="Year", height=100, font=font_1,compound="center")
        self.monthOption = CTkOptionMenu(self.optionMenuFrame,values=["1","2","3","4","5","6","7","8","9","10","11","12"],height=100,font=font_1)
        self.monthOption.set(time.month)
        self.monthOptionLabel = CTkLabel(self.optionMenuFrame,text="Month", height=100, font=font_1,compound="center")
        
        self.materialCost = CTkLabel(self.inventoryFrame, text = "Material Cost", width= 200 , height=50, text_color="Black", font= font_1, compound="center", bg_color="LightBlue", corner_radius=3)
        self.revenueLabel = CTkLabel(self.inventoryFrame, text = "Revenue", width= 200 , height=50, text_color="Black", font= font_1, compound="center", bg_color="LightBlue", corner_radius=3)
        self.profitLabel = CTkLabel(self.inventoryFrame, text = "Profit", width= 200 , height=50, text_color="Black", font= font_1, compound="center", bg_color="LightBlue", corner_radius=3)
        self.netProfitLabel = CTkLabel(self.inventoryFrame, text = "Net Profit", width= 200 , height=50, text_color="Black", font= font_1, compound="center", bg_color="LightBlue", corner_radius=3)

        self.materialCostPrice = CTkLabel(self.inventoryFrame,   text="0",height=50, text_color="Black", font= font_1, compound="center", bg_color="#113377", corner_radius=3)
        self.revenueLabelPrice = CTkLabel(self.inventoryFrame,   text="0",height=50, text_color="Black", font= font_1, compound="center", bg_color="#113377", corner_radius=3)
        self.profitLabelPrice = CTkLabel(self.inventoryFrame,    text="0",height=50, text_color="Black", font= font_1, compound="center", bg_color="#113377", corner_radius=3)
        self.netProfitLabelPrice = CTkLabel(self.inventoryFrame, text="0",height=50, text_color="Black", font= font_1, compound="center", bg_color="#113377", corner_radius=3)


#--------------------------------------------- Inventory Grid ----------------------------------------------------
        self.optionMenuFrame.grid(row = 0 , column =0 , columnspan = 2 , sticky = "NSEW", padx = 10)
        self.optionMenuFrame.grid_columnconfigure((1,3) , weight=1)
        self.optionMenuFrame.grid_columnconfigure((0,4) , weight=0  )
        self.yearOptionLabel.grid(row = 0 , column = 0, padx = 10, pady = 10)
        self.yearOption.grid(row = 0 , column = 1, padx = 10 , pady = 10, sticky ="NSEW")
        self.monthOptionLabel.grid(row = 0 , column = 2, padx = 10, pady = 10)
        self.monthOption.grid(row = 0 , column = 3, padx = 10 , pady = 10, sticky ="NSEW")
        
        self.materialCost.grid(row = 1 , column = 0 , sticky = "NSEW", pady = 50, padx = (10,0))
        self.revenueLabel.grid(row = 2 , column = 0 , sticky = "NSEW", pady = 50, padx = (10,0))
        self.profitLabel.grid(row = 3 , column = 0 , sticky = "NSEW", pady = 50, padx = (10,0))
        self.netProfitLabel.grid(row = 4 , column = 0 , sticky = "NSEW", pady = 50, padx = (10,0))
        
        self.materialCostPrice.grid(row = 1 , column = 1 , sticky = "NSEW", pady = 50, padx = (0,10))
        self.revenueLabelPrice.grid(row = 2 , column = 1 , sticky = "NSEW", pady = 50, padx = (0,10))
        self.profitLabelPrice.grid(row = 3 , column = 1 , sticky = "NSEW", pady = 50, padx = (0,10))
        self.netProfitLabelPrice.grid(row = 4 , column = 1 , sticky = "NSEW", pady = 50, padx = (0,10))
        
        self.SearchClicked(1,"Customers", "Price" , '')
#-------------------------------------------- Import Function -----------------------------------------------------



    def select_record(self, e):
        """"Select a record in the treeview and fill it in the entries"""
        # self.id_entry.delete(0,END)
        self.name_entry.delete(0,END)
        self.category_entry.delete(0,END)
        self.quantity_entry.delete(0,END)
        self.cost_entry.delete(0,END)

        self.selected = self.import_treeview.focus()
        self.values = self.import_treeview.item(self.selected,'values')

        # self.id_entry.insert(0,self.values[0])
        self.name_entry.insert(0,self.values[0])
        self.category_entry.insert(0,self.values[1])
        self.quantity_entry.insert(0,self.values[2])
        self.cost_entry.insert(0,self.values[3])



    def fetch_data_from_entries(self):
        values = (self.name_entry.get(), self.category_entry.get().lower(),self.quantity_entry.get(),self.cost_entry.get(),self.sell_entry.get(),f"{self.date.date()}")
        return values
    
    def getVarValue(self,e):
        self.searchVar = self.searchOptionBtn.get()
        self.search_entry.configure(placeholder_text = self.searchOptionBtn.get())

    #Button to add Something in the database
    def import_add_clicked(self,e):  
        if self.count % 2:
            self.import_treeview.insert(parent='', index='end', text='', values= self.fetch_data_from_entries(), tags="evenrow")
            self.count +=1
        else:
            self.import_treeview.insert(parent='', index='end', text='', values= self.fetch_data_from_entries(), tags="oddrow")
            self.count +=1

    def remove_from_DB(self):
        msg = messagebox.askyesno(title= "Remove Warning!",message="Do you really Want To Remove this items from Data Base?")
        if msg == 1 :
            selected = self.import_treeview_2.selection()
            for item in selected:
                value = self.import_treeview_2.item(item,"values")
                # print(value[0], value[1] , value[2])
                self.import_treeview_2.delete(item)
                remove_from_DB("Material",value[0])


        
    #Button to Update Smthng in the DB    
    def import_update_clicked(self):
        selected = self.import_treeview.selection()
        #Grab Record values
        # update_DB("Import",self.name_entry.get(),self.category_entry.get(),self.quantity_entry.get(),self.cost_entry.get(),f"{self.date.date()}")
        self.import_treeview.item(selected[0], values=self.fetch_data_from_entries())

    #Button to remove smthng from the treeview
    def import_rmv_clicked(self):
        x = self.import_treeview.selection()
        for item in x:
            self.import_treeview.delete(item)
    #Button to apply the changes of the DB
    def import_apply_clicked(self):
        tablename = self.tableName.get()
        for item in self.import_treeview.get_children():
            values = self.import_treeview.item(item, 'values')

            Name = values[0]
            Category = values[1]
            Quantity = values[2]
            Cost = values[3]
            sell = values[4]
            
            self.import_treeview_2.insert('', "end", values=values)
            add_to_DB(1,tablename, values)
            
            incre_on_locker(self.tableName.get(),Name,Quantity,Category,Cost,sell)
        self.import_treeview.delete(*self.import_treeview.get_children())


#------------------------------------------ Material Functions -------------------------------------------------------

    def materialUpdateClicked(self):
        selected = self.materialTreeView.focus()
        values = self.materialTreeView.item(selected, "values")
        self.materialTreeView.item(selected,values=(values[0],values[1],values[2],self.materialUpdateEntry.get(),values[4]))
        update_DB("Locker", values[0],self.materialUpdateEntry.get())
        
    def materialRemoveClicked(self):
        msg = messagebox.askyesno(title= "Remove Warning!",message="Do you really Want To Remove this items from Data Base?")
        if msg == 1 :
            selected = self.materialTreeView.selection()
            for item in selected:
                value = self.materialTreeView.item(item,"values")
                self.materialTreeView.delete(item)
                remove_from_DB("Locker",value[0])
                
                
                

#------------------------------------------ Mitual Function -----------------------------------------------------------
    def SearchClicked(self,e,tablename,searched,value):
            fetched = fetch_from_DB(tablename, searched ,value)
            
            # self.customerTreeview.delete(*self.customerTreeview.get_children())
            if tablename == "Locker":
                self.materialTreeView.delete(*self.materialTreeView.get_children())
            if tablename == "Customer":
                self.customerTreeview.delete(*self.customerTreeview.get_children())
            if tablename == "Material" or tablename == "Equipments": 
                self.import_treeview_2.delete(*self.import_treeview_2.get_children())
                
            self.count = 0 
          

                
            for item in fetched:
                if self.count %2 :
                    self.count += 1 
                    if tablename == "Locker":
                        self.materialTreeView.insert("", "end",values=(item[0], item[1], item[2], item[3],item[4]),tags="evenrow")
                    if tablename == "Customers":
                        self.customerTreeview.insert("", "end",values=(item[0], item[1], item[2], item[3],item[4], item[5]),tags="evenrow")
                    if tablename == "Material" or tablename == "Equipments":
                        self.import_treeview_2.insert("", "end",values=(item[0], item[1], item[2], item[3],item[4],item[5]),tags="evenrow")
            
                        
                else:
                    self.count -= 1 
                    if tablename == "Locker":
                        self.materialTreeView.insert("", "end",values=(item[0], item[1], item[2], item[3],item[4]),tags="oddrow")
                    if tablename == "Customers":
                        self.customerTreeview.insert("", "end",values=(item[0], item[1], item[2], item[3],item[4], item[5]),tags="oddrow")
                    if tablename == "Material"or tablename == "Equipments":
                        self.import_treeview_2.insert("", "end",values=(item[0], item[1], item[2], item[3],item[4],item[5]),tags="oddrow")
                        
                        
    def return_color(self):
        """ Return all Buttons' Color to transparent """
        self.Export_button.configure(bg_color = "transparent", text_color = "white")
        self.import_button.configure(bg_color = "transparent", text_color = "white")
        self.Materual_button.configure(bg_color = "transparent", text_color = "white")
        self.Customer_button.configure(bg_color = "transparent", text_color = "white")
        self.Inventory_button.configure(bg_color = "transparent", text_color = "white")
        # self.Apply_button.configure(bg_color = "transparent", text_color = "white")
        

    def forgetframes(self):
        """ Delete all Frames of the menu before starting a new frame """
        
        self.exportMainFrame.grid_forget()
        self.importMainFrame.grid_forget()
        self.inventoryFrame.grid_forget()
        self.customersMainFrame.grid_forget()
        self.materialMainFrame.grid_forget()
