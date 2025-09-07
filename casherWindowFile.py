

import os
# import tkinter
import datetime as dt

from customtkinter import *
from tkinter import ttk
from tkinter import messagebox
from app import *
import appOnDB
from DBFunctions import *

font_1= ("Oswald", 20 , "bold" )
font_big = ("OSwald" , 30 , "bold")
font_3= ("Oswald", 12 , "bold")
font_2= ("Oswald", 16 , "bold")
font_4 = ("Oswald", 15 , "bold")


main_color = "#9a1100"
secondary_color = "#0A0a0a"


class casherWindow (CTkToplevel):
    """ Top level window (Locker Window) 'Only Admins and cashers are allowed'"""
    def __init__(self, master,language = "E"):
        super().__init__(master)

        self.geometry("1200x900"+"200+200")
        self.minsize(1200,900)
        self.title("Casher Window")
        
        self.state("zoomed")
        self.language = language

        self.price = 0
        self.protocol("WM_DELETE_WINDOW",self.close)

        self.grid_columnconfigure((0,1,2,3) , weight=1)
        self.grid_rowconfigure((1,3,4), weight = 1)     

        self.mainLabelFrame = CTkFrame(master=self, fg_color="midnightblue")
        self.mainLabelFrame.grid(column = 0 , row = 0 , sticky = NSEW,padx= 20, pady = (20,0), columnspan = 5)


        #labels configuration 
        self.mainLabel = CTkLabel(master=self.mainLabelFrame , text_color="#FFFFFF", font=font_1 , bg_color="midnightblue", text="Casher" )
        self.mainLabel.pack( pady = 10)

        self.treeViewFrame =CTkFrame(self, bg_color="#080808")
        self.treeViewFrame.grid(column = 0 , row = 1 , columnspan = 5, sticky= NSEW, padx= 20 , pady= (20,0))


        #-----------------Creating Casher TreeView---------------------
        self.casherTreeView = ttk.Treeview(self.treeViewFrame)
        columnnames = ["Category", "Name","Quantity"]
        self.casherTreeView.column("#0", width = 0 , stretch= NO)
        self.casherTreeView.configure(column=columnnames)
        self.casherTreeView.heading(column="Category", text="Category")
        self.casherTreeView.heading(column="Name", text="Name")
        self.casherTreeView.heading(column="Quantity", text="Quantity")
        self.casherTreeView.column("Name", stretch=YES)
        self.casherTreeView.column("Category", stretch=NO, width= 100)
        self.casherTreeView.column("Quantity", stretch=NO,width=100)

        # self.casherTreeView.bind("<ButtonRelease-1>", self.selectrecord1)


        self.treeViewFrame.grid_rowconfigure((0,1,2), weight = 1)
        self.treeViewFrame.grid_columnconfigure((0,1,2,3,4), weight=3)
     

        
        
        #-------------------Griding of the treeview_-------------------
        self.casherTreeView.grid(row = 0 , rowspan=1, column=0, columnspan=5,padx = 10, pady=10, sticky=NSEW)

        #==================Creating treeview Entries=====================
        self.casherIdLabel = CTkLabel(self.treeViewFrame, text="Category", font=font_2,anchor=CENTER)
        # self.casherNameLabel = CTkLabel(self.treeViewFrame, text="Name", font=font_2,anchor=CENTER)
        self.casherQuantityLabel = CTkLabel(self.treeViewFrame, text="Quantity", font=font_2,anchor=CENTER)

        self.casherIdEntry = CTkEntry(self.treeViewFrame, placeholder_text="Category")
        self.casherIdEntry.bind("<Return>",self.onSearchClicked)
        # self.casherNameEntry = CTkEntry(self.treeViewFrame, placeholder_text="Name")


        self.casherQuantityEntry = CTkEntry(self.treeViewFrame, placeholder_text="Quantity")

        self.casherAddBtn = CTkButton(self.treeViewFrame, text="Add", font = font_3 , command=self.onAddClicked)
        self.casherSearchBtn = CTkButton(self.treeViewFrame, text="Search", font = font_3, command=lambda : self.onSearchClicked(1))
        self.casherUpdateBtn = CTkButton(self.treeViewFrame, text="Update", font = font_3, command= self.onUpdateClicked)
        self.casherRemoveBtn = CTkButton(self.treeViewFrame, text="Remove" , fg_color=appOnDB.main_color , font = font_3, command=self.onRemoveClicked)

        #=================Entries and Buttons Grid System===============

        self.casherIdEntry.grid(row=1 , column = 1,columnspan = 3, padx = 5,pady= (0,10), sticky = NSEW)
        # self.casherNameEntry.grid(row=1 , column = 4, columnspan = 2,padx = 10, pady= (10,0), sticky = NSEW)
        self.casherQuantityEntry.grid(row=2 , column = 1, columnspan = 1,padx = 5,pady= (0,10), sticky = NSEW)

        self.casherIdLabel.grid(row=1 , column = 0, padx = 5,pady= (0,10))
        # self.casherNameLabel.grid(row=1 , column = 3, padx = 10, pady= (10,0))
        self.casherQuantityLabel.grid(row=2 , column = 0, padx = 5,pady= (0,10))

        self.casherSearchBtn.grid(row = 1,column = 4 , padx = 5 , sticky = NSEW,pady= (0,10))
        self.casherAddBtn.grid(row = 2, column = 2  , padx = 5 , sticky = NSEW,pady= (0,10))
        self.casherUpdateBtn.grid(row = 2,column = 3 , padx = 5 , sticky = NSEW,pady= (0,10))
        self.casherRemoveBtn.grid(row = 2,column = 4 , padx = 5 , sticky = NSEW,pady= (0,10))

        

        #=================Options Frame and grid=========================
        self.casherOptFrame = CTkFrame(self, height=30, fg_color="transparent",border_width=2, border_color="#ff004a")
        self.casherOptFrame.grid(row = 2, column = 0 ,columnspan = 5, sticky = NSEW,padx = 20 , pady = 20)
        self.casherOptFrame.grid_columnconfigure((0,2,4,6), weight=1)

        self.casherAIToption = CTkCheckBox(self.casherOptFrame, width=200, height=30, text="Air Intake", checkmark_color="#000" ,fg_color="#ff004a", command=lambda: self.onRadioClicked("Air Intake"))
        self.casherAIToption.grid(row = 0 , column = 0 , columnspan = 1,sticky = NSEW, padx = 10, pady = 10)

        self.casherDPoption = CTkCheckBox(self.casherOptFrame, width=200, height=30, text="Down Pipe",checkmark_color="#000" ,fg_color="#ff004a", command=lambda: self.onRadioClicked("Down Pipe"))
        self.casherDPoption.grid(row = 0 , column = 2 , columnspan = 1,sticky = NSEW, padx = 10, pady = 10)


        self.casherFEoption = CTkCheckBox(self.casherOptFrame, width=200, height=30, text="Full ExaustSystem",checkmark_color="#000" ,fg_color="#ff004a", command=lambda: self.onRadioClicked("Full ExhaustSystem"))
        self.casherFEoption.grid(row = 0 , column = 4 , columnspan = 1,sticky = NSEW, padx = 10, pady = 10)

        self.casherHEoption = CTkCheckBox(self.casherOptFrame, width=200, height=30, text="Half ExaustSystem",checkmark_color="#000" ,fg_color="#ff004a", command=lambda: self.onRadioClicked("Half ExhaustSystem"))
        self.casherHEoption.grid(row = 0 , column = 6 , columnspan = 1,sticky = NSEW, padx = 10, pady = 10)
        
        self.casherFeeEntry = CTkEntry(self.casherOptFrame, width= 200 , height= 30 , placeholder_text="Custom Fees")
        self.casherFeeEntry.grid(row = 0 , column =  8 , columnspan = 1 , sticky= 'NSEW' , padx = 10 , pady = 10 )
        self.casherFeeEntry.bind("<Return>", lambda e: self.onFeesClicked())
        #================================================================
        #-----------------Creating Casher TreeView2---------------------
        self.casherTreeView2Frame = CTkFrame(self)
        self.casherTreeView2Frame.grid(row = 3 , column = 0 , columnspan = 5 , sticky =NSEW, padx = 20)
        self.casherTreeView2Frame.grid_rowconfigure((0,1,2), weight= 1)
        self.casherTreeView2Frame.grid_columnconfigure((0,1), weight= 1)

        self.casherTreeView2 = ttk.Treeview(self.casherTreeView2Frame)
        columnnames = ["Name", "Quantity","Price"]
        self.casherTreeView2.column("#0", width = 0 , stretch= NO)
        self.casherTreeView2.configure(column=columnnames)
        self.casherTreeView2.heading(column="Name", text="Name")
        self.casherTreeView2.heading(column="Quantity", text="Quantity")
        self.casherTreeView2.heading(column="Price", text="Price")
        self.casherTreeView2.column("Name", stretch=YES)
        self.casherTreeView2.column("Quantity", stretch=NO, width= 100)
        self.casherTreeView2.column("Price", stretch=NO,width=100)

        self.totalPriceLabel = CTkLabel(self.casherTreeView2Frame, text="Total Price", bg_color=appOnDB.main_color, font= font_2)
        self.totalPrice = CTkLabel(self.casherTreeView2Frame, bg_color= appOnDB.main_color,fg_color="transparent", font = font_2, text="0")

        # self.totalPrice.insert(0,self.price)
        self.saveBtn = CTkButton(self.casherTreeView2Frame, text="Save" , font=font_3, hover_color="#004400", command=self.onSaveClicked)
        if self.language == "ع":

            self.mainLabel.configure(text = "الكاشير")
            self.casherAddBtn.configure(text = "اضافة", font = font_1)
            self.casherRemoveBtn.configure(text = "حذف", font = font_1)
            self.casherSearchBtn.configure(text = "بحث", font = font_1)
            self.casherIdEntry.configure(placeholder_text = "الصنف" , font = font_1)
            self.casherIdLabel.configure(text = "الصنف" , font = font_1)
            self.casherQuantityLabel.configure(text = "الكمية", font = font_1)
            self.casherQuantityEntry.configure(placeholder_text = "الكمية", font = font_1)
            self.casherUpdateBtn.configure(text = "تعديل", font = font_1)
            self.saveBtn.configure(text = "حفظ", font = font_1)
            self.totalPriceLabel.configure(text = "السعر الكلي")

            self.casherTreeView.heading(column="Category", text="الصنف")
            self.casherTreeView.heading(column="Name", text="الاسم")
            self.casherTreeView.heading(column="Quantity", text="العدد")

            self.casherTreeView2.heading(column="Name", text="الاسم")
            self.casherTreeView2.heading(column="Quantity", text="العدد")
            self.casherTreeView2.heading(column="Price", text="السعر")

            self.casherAIToption.configure(text = "فلتر هواء انتيك" , font = font_1)
            self.casherDPoption.configure(text = "ماسورة داون بايب" , font = font_1)
            self.casherFEoption.configure(text = "شكمان كامل" , font = font_1)
            self.casherHEoption.configure(text = "نصف شكمان - ديول - علبة فالف" , font = font_1)

        #---------------- Tree View 2 Frame Grid System------------------
        self.totalPriceLabel.grid(row = 1 , column = 0 , sticky = NSEW)
        self.totalPrice.grid(row = 1 , column = 1 , sticky = NSEW)
        self.saveBtn.grid(row = 2 , column = 0 , columnspan = 2, sticky = NSEW , pady = 5)
        self.casherTreeView2.grid(row= 0 , column= 0 , columnspan=2,sticky=NSEW)
        #------------------------------Fetching Data----------------------------
        self.dataFetched = db.execute(f'''Select * from Locker''')
        self.count = 0
        for item in self.dataFetched:  
            self.count += 1
            if self.count % 2 :
                self.casherTreeView.insert("",index=self.count ,values=(item[1],item[0],item[2]), tags="evenrow")
            else:
                self.casherTreeView.insert("",index=self.count ,values=(item[1],item[0],item[2]), tags="oddrow")
        #---------------------- -------------------------------------------------
        

        
    countAIT = 0.0
    countFE = 0.0 
    countDP = 0.0 
    countHE = 0.0
    Feesprice = 0.0
    
    def onFeesClicked(self):
        self.price -= self.Feesprice 
        self.Feesprice = float(self.casherFeeEntry.get())
        self.price += self.Feesprice
        self.totalPrice.configure(text = self.price)
        
    def onAddClicked(self):

        self.selected = self.casherTreeView.focus()
        self.values = self.casherTreeView.item(self.selected,"values") 
        Name = self.values[1]
        
        self.fetch = db.execute(f"""SELECT Price FROM Locker WHERE Name = '{Name}' """)
        count = 0 
        for item in self.fetch:
            count += 1
            self.casherTreeView2.insert('',count,values= (Name ,self.casherQuantityEntry.get(), item[0]) )
            self.price += float(self.casherQuantityEntry.get()) *  float(item[0])
            self.totalPrice.configure(text=f"{self.price}")    

    def onRemoveClicked(self):
        self.selected = self.casherTreeView2.focus()

        self.values = self.casherTreeView2.item(self.selected,"values")
        Cost = float(self.values[2])
        Quantity = float(self.values[1])
        self.price -= Quantity * Cost
        self.totalPrice.configure(text = self.price)
        self.casherTreeView2.delete(self.selected)

        pass

    def onSearchClicked(self, e):
        Category = self.casherIdEntry.get().lower()
        fetched= db.execute(f'''SELECT Category , Name, Quantity FROM Locker WHERE Category = '{Category}' ''')    if Category else db.execute(f"SELECT Category, Name , Quantity FROM Locker")   
        count = 0 
        self.casherTreeView.delete(*self.casherTreeView.get_children())
        for item in fetched:
            self.casherTreeView.insert('', count , values=(item[0], item[1],item[2]))
            count +=1 

    def onUpdateClicked(self):

        fetched = self.casherTreeView2.focus()
        values = self.casherTreeView2.item(fetched,"values")
        self.price -= float(values[1]) * float(values[2])
        self.casherTreeView2.item(fetched,values=(values[0],self.casherQuantityEntry.get(),values[2]))
        self.price += float(self.casherQuantityEntry.get()) * float(values[2])
        self.totalPrice.configure(text = f'{self.price}')
        

        
    def onRadioClicked(self,radioname):
        if radioname == "Full ExhaustSystem":
            if self.countFE == 0 : self.price += 2500 ; self.countFE = 1 
            else : self.price -= 2500 ; self.countFE = 0
            self.totalPrice.configure(text = f"{self.price}")
        if radioname == "Half ExhaustSystem":
            if self.countHE == 0 : self.price += 1400 ; self.countHE = 1 
            else : self.price -= 1400 ; self.countHE = 0
            self.totalPrice.configure(text = f"{self.price}")
        if radioname == "Down Pipe":
            if self.countDP == 0 : self.price += 1000 ; self.countDP = 1 
            else : self.price -= 1000 ; self.countDP = 0
            self.totalPrice.configure(text = f"{self.price}")
        if radioname == "Air Intake":
            if self.countAIT == 0 : self.price += 400 ; self.countAIT = 1 
            else : self.price -= 400 ; self.countAIT = 0
            self.totalPrice.configure(text = f"{self.price}")



    def onSaveClicked(self):
        self.window = CTkToplevel()
        self.window.geometry("300x300+800+350")
        self.window.title("Customer Information")
        self.window.after(0, lambda: self.state("withdrawn"))
        self.window.focus()
        self.window.maxsize(300,300)
        self.frame = CTkFrame(self.window)

        self.customerName = CTkEntry(self.frame, placeholder_text="Customer Name")
        self.customerCar = CTkEntry(self.frame, placeholder_text="Customer Car")
        self.customerPhone = CTkEntry(self.frame, placeholder_text="Phone Number")
        self.customerPayment = CTkEntry(self.frame, placeholder_text="Payment Method")

        self.customerNameLabel = CTkLabel(self.frame, text="Name", anchor=CENTER)
        self.customerCarLabel = CTkLabel(self.frame,text="Car", anchor=CENTER)
        self.customerPhoneLabel = CTkLabel(self.frame,text="Phone", anchor=CENTER)
        self.customerPaymentLabel = CTkLabel(self.frame,text ="Payment", anchor=CENTER)
        

        self.submitBtn = CTkButton(self.frame, text="Submit", hover_color="#004400" , command=self.onSubmitClicked)
        self.cancelBtn = CTkButton(self.frame, text="Cancel", hover_color="#660000", command=self.onSubmitClicked)


        
        #===============================Grid System==============================

        self.window.grid_columnconfigure(0,weight=1)
        self.window.grid_rowconfigure(0,weight=1)

        self.frame.grid(row = 0 , column = 0 , sticky = NSEW, padx = 5, pady = 5)
        self.frame.grid_columnconfigure((0,1,2), weight=1)
        self.frame.grid_rowconfigure((0,1,2,3), weight=1)

        self.customerNameLabel.grid(row = 0 , column = 0  )
        self.customerCarLabel.grid(row = 1 , column = 0 )
        self.customerPhoneLabel.grid(row = 2 , column = 0  )
        self.customerPaymentLabel.grid(row = 3 , column = 0)
        
        self.customerName.grid(row = 0 , column = 1  ,columnspan = 3, sticky = "EW")
        self.customerCar.grid(row = 1 , column = 1  ,columnspan = 3, sticky = "EW")
        self.customerPhone.grid(row = 2 , column = 1  ,columnspan = 3, sticky = "EW")
        self.customerPayment.grid(row = 3, column =  1 ,columnspan = 3, sticky = "EW")
        
        self.submitBtn.grid(row = 4 ,column = 2 , rowspan = 2 , columnspan = 2 , sticky = NSEW, padx = 5)
        self.cancelBtn.grid(row = 4 ,column = 0 , rowspan = 2 , columnspan = 2 , sticky = NSEW, padx = 5)


        self.window.protocol("WM_DELETE_WINDOW", self.onCancelClicked)



    def onSubmitClicked(self):
        Name = self.customerName.get()
        Car = self.customerCar.get()
        Phone = self.customerPhone.get()
        payment = self.customerPayment.get()
        amount = self.price
        

        add_to_DB(1,"Customers", (Name,Car,Phone,payment,amount,f"{date.date()}") )

        for i in self.casherTreeView2.get_children():
            value = self.casherTreeView2.item(i,"values")
            print(value[0] , value[1], value[2])
            add_to_DB(1,"Export", (value[0], value[1],value[2],f"{date.date()}"))
            decre_on_locker("Locker",value[0],value[1])
        self.window.destroy()
        self.state("zoomed")




    def onCancelClicked(self):
        self.window.destroy()
        self.state("zoomed")

    def close(self):

        
        """Function to close the window (Locker)"""
        self.withdraw()
        appOnDB.joining.restore(self, main_root)
        self.root.after(0 ,lambda : self.root.state("zoomed"))

    
    def on_exit_recieve(self, root):
        """ Recieves the parent window of the lockerwindow """
        global main_root
        main_root = root   