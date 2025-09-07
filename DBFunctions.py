import sqlite3
import os 
import datetime as dt


# Change Current working dir
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Create database file
db = sqlite3.connect(r".\DB\app.db")

# Setting up the cursor
cr = db.cursor()

def save_and_close():
    ''' Function to commit and close the Database'''
    db.commit()  # Save (commit) Changes in database
    print("The Database is saved and closed")  # close Database

# db.execute(f'''CREATE TABLE Export (
#                ID INT PRIMARY KEY NOT NULL,
#                NAME text NOT NULL,
#                Category text NOT NULL,
#                Quantity INT NOT NULL,
#                Cost INT NOT NULL
# )
# ''')



date = dt.datetime.now()



def add_to_DB(e,tabelname,values):
    '''Add an item in the database'''
    print(values,date)
    print(tabelname)
    db.execute(f''' INSERT INTO {tabelname} VALUES {values} ''')
    save_and_close()


def remove_from_DB(tablename,Name):
    '''Remove an item from the database'''
    db.execute(f'''DELETE FROM {tablename} WHERE Name = '{Name}' ''')
    db.commit()

def fetch_from_DB(tablename,searched,value):
    # print(tablename)
    # print(value)
    if value != '':
        fetched = db.execute(f'''SELECT * FROM {tablename} WHERE {searched} = '{value}' ''')
    else:
        fetched = db.execute(f'''SELECT * FROM {tablename} ''')
    return fetched
        
def decre_on_locker(tableName,Name,quantity):
            db.execute(f"""UPDATE {tableName} SET Quantity = Quantity - {quantity} WHERE Name = '{Name}';""")
            db.commit()

def incre_on_locker(tableName,Name,quantity,Category = None,Cost = None,Sell = None):
    
    if tableName == "Locker":

        check = db.execute(f""" SELECT Category FROM {tableName} WHERE Name ='{Name}' """)

        i = check.fetchone()
        if i != None: 
                print("Updated")
                db.execute(f"""UPDATE locker SET Quantity = Quantity + {quantity} WHERE Name = '{Name}';""")
                db.commit()
        else:
            print("Added")
            db.execute(f"""INSERT INTO {tableName} VALUES {Name,Category,quantity,Cost,Sell}""")
            db.commit()
    
    



def update_DB(tablename,Name,Cost):
    '''Update an item in the Database'''
    db.execute(f'''UPDATE {tablename} SET Cost = {Cost} WHERE Name = '{Name}' ''')
    save_and_close()

# def fetch_data_from_entries():
#         values = (1, "asdfgasdf", "dasfsda",200 ,100, f"{date.date()}")
#         return values


# print(date.date())
# add_to_DB("Import" , fetch_data_from_entries(), date)
# print("Table Created")

    