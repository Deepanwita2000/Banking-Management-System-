# create acc
# del acc
# update acc
# display all acc
# display with id

import sqlite3
conn = sqlite3.connect('bank.db') # connect to an existing db or create a new one
cursor=conn.cursor()

def add_customer():
    pass
    conn.commit()
    cursor.close()
    conn.close()

def delete_customer():
    pass
    conn.commit()
    cursor.close()
    conn.close()