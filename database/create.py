import sqlite3

conn = sqlite3.connect('bank.db')
cursor = conn.cursor()

# Create Customers table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Customers(
        cust_id INTEGER PRIMARY KEY AUTOINCREMENT,
        fname TEXT NOT NULL,
        lname TEXT NOT NULL,
        address TEXT,
        gender TEXT,
        age TEXT,
        email TEXT UNIQUE
    )
''')

# Create Accounts table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Accounts(
        acc_id INTEGER PRIMARY KEY AUTOINCREMENT,
        cust_id INTEGER,
        acc_type TEXT,
        balance REAL,
        FOREIGN KEY(cust_id) REFERENCES Customers(cust_id)
    )
''')

# Create Transactions table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Transactions(
        trans_id INTEGER PRIMARY KEY AUTOINCREMENT,
        acc_id INTEGER,
        trans_type TEXT,
        amount REAL,
        date DATE,
        FOREIGN KEY(acc_id) REFERENCES Accounts(acc_id)
    )
''')

# -------------------------------------------
# Make Accounts auto-increment start from 1001
# -------------------------------------------

# Remove previous sequence entry
cursor.execute("DELETE FROM sqlite_sequence WHERE name='Accounts'")

# Insert new starting sequence (1001 will be next)
cursor.execute("INSERT INTO sqlite_sequence (name, seq) VALUES ('Accounts', 1000)")

conn.commit()
cursor.close()
conn.close()























# import sqlite3
# conn = sqlite3.connect('bank.db') # connect to an existing db or create a new one
# cursor=conn.cursor()

# # create dept table

# cursor.execute(
#    '''CREATE TABLE IF NOT EXISTS Customers(
#        cust_id INTEGER PRIMARY KEY , 
#        fname TEXT NOT NULL ,
#        lname TEXT NOT NULL ,
#        address TEXT , 
#        gender TEXT , 
#        age TEXT , 
#        email TEXT UNIQUE)'''
# ) 

# cursor.execute('''
#                 CREATE TABLE IF NOT EXISTS Accounts(
#                acc_id INTEGER PRIMARY KEY,
#                cust_id INTEGER , 
#                acc_type TEXT ,
#                balance REAL, 
#                FOREIGN KEY(cust_id) REFERENCES Customers(cust_id)            
#                )                
# ''')

# cursor.execute('''
#                 CREATE TABLE IF NOT EXISTS Transactions(
#                trans_id INTEGER PRIMARY KEY,
#                acc_id INTEGER , 
#                 trans_type TEXT ,
#                amount REAL, 
#                date DATE,

#                FOREIGN KEY(acc_id) REFERENCES Accounts(acc_id)            
#                )                
# ''')
# conn.commit()
# cursor.close()
# conn.close()
