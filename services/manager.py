from database.create import *
from models.customers_details import Customer
class BankManager():
    def __init__(self):
        self.customer_list=[]
        self.user_emails={}

    def add_customer(self):
        # creat customer
        conn = sqlite3.connect('bank.db') # connect to an existing db or create a new one
        cursor=conn.cursor()
        reply=input("Do u have acct ? (yes/no) : ").lower()
        if reply == 'yes'.lower():
            acc_num = int(input("Enter your account number : "))

            try:
                rows = cursor.execute("SELECT acc_id, cust_id FROM Accounts WHERE acc_id = ?", (acc_num,))
                t = rows.fetchall()
                cust_id = t[0][1]
                print("You are an existing user.")
                return
            except:
                print("Invalid account number!")

            
        fname = input("enter a first name : ")
        lname = input("enter a last name : ")
        address = input("enter  address eg. [city,state] name only: ")
        gender = input("enter  gender: ")
        if not gender.isalpha():
            print("gender must be in char")
            return
        age = int(input("enter age : "))
        if not age.is_integer():
            print("invalid age..")
            return
        
        email = input("enter email : ")
        if not email.endswith("@gmail.com") :
            print("missing @gmail.com!!!⭐")
            return

        cust=Customer(fname , lname , address , gender,email,age)
            
        # add to db
        cursor.execute(
                    '''
                    INSERT INTO Customers (fname, lname, address, gender, age, email)
                    VALUES (?, ?, ?, ?, ?, ?)
                    ''',
                    (fname, lname, address, gender, age, email)
                )
        rows=cursor.execute(
                    '''
                    select email from Customers 
                    '''
                )
        t=rows.fetchone()
        # self.customer_list.append(t)
        print(t)
        # print(self.customer_list[0])
        conn.commit()
        cursor.close()
        conn.close()



          
        
        
        
        # update db
        # delete db
        # display db

    def display_customers(self):
        conn = sqlite3.connect('bank.db')
        cursor = conn.cursor()
        rows = cursor.execute('select * from Customers')
        all_custs = rows.fetchall()
        # display custmers...
        print("cust_id  | fname | lname | address | gender | age | email")
        for i in all_custs:
            print(f"{i[0]} | {i[1]} | {i[2]} | {i[4]} | {i[5]} | {i[6]} ")
        conn.commit()
        cursor.close()
        conn.close()

    def search_customer_profile(self):
        conn = sqlite3.connect('bank.db') # connect to an existing db or create a new one
        cursor=conn.cursor()
        # reply=input("Do u have acct ? (yes/no) : ").lower()
        # if reply == 'yes'.lower():
        #     print("You are an existing user.")
        #     return
       
        acc_num = int(input("enter your account number : "))
        try:
            rows=cursor.execute(
                    f'select acc_id,cust_id  from Accounts where acc_id = {acc_num}')
            t : list[tuple]=rows.fetchall() # [(acc_id,),]
            cust_id = t[0][1]
            # print(f"Current Balalce : {curr_bal}")
        except:
            print("invalid acct number !")
            return
        rows=cursor.execute(
                    f'select *  from Customers where cust_id = {cust_id}')
        print("________________  Details _____________________")
        user_info = rows.fetchall()
        for i in user_info:
            print(
                    f"ID: {i[0]}\n"
                    f"First Name: {i[1]}\n"
                    f"Last Name: {i[2]}\n"
                    f"Address: {i[3]}\n"
                    f"Gender: {i[4]}\n"
                    f"Age: {i[5]}\n"
                    f"Email: {i[6]}"
                )
            print()
        conn.commit()
        cursor.close()
        conn.close()
    
    def update_customer_account(self):
        conn = sqlite3.connect('bank.db')
        cursor = conn.cursor()

        acc_num = int(input("Enter your account number : "))

        try:
            rows = cursor.execute("SELECT acc_id, cust_id FROM Accounts WHERE acc_id = ?", (acc_num,))
            t = rows.fetchall()
            cust_id = t[0][1]
        except:
            print("Invalid account number!")
            cursor.close()
            conn.close()
            return

        fields = {
            1: ("fname", "First Name"),
            2: ("lname", "Last Name"),
            3: ("address", "Address"),
            4: ("gender", "Gender"),
            5: ("age", "Age"),
            6: ("email", "Email")
        }

        while True:
            print("\nYou can update:")
            for key, val in fields.items():
                print(f"Enter {key} for {val[1]}")

            choice = int(input("Choose an option: "))

            if choice not in fields:
                print("Invalid choice.")
                continue

            column, label = fields[choice]
            new_value = input(f"Enter new {label}: ")

            if column == "age":
                new_value = int(new_value)

            cursor.execute(
                f"UPDATE Customers SET {column} = ? WHERE cust_id = ?",
                (new_value, cust_id)
            )

            conn.commit()
            print(f"{label} updated successfully!")

            reply = input("Do you want to update more? (yes/no): ").lower()
            if reply == "no":
                break

        cursor.close()
        conn.close()

    def create_account(self):
        flag = False
        x_id=0
        conn = sqlite3.connect('bank.db') # connect to an existing db or create a new one
        cursor=conn.cursor()
        choice = input("Are u a registered user? (yes/no) : ").lower()
      
      
        if choice == 'no'.lower():
            register = int(input("press 1 for registration : "))
            if register == 1:
                self.add_customer()
                return
       
                   
        try:
            email = input("enter email to create acct : ")
            if not email.endswith("@gmail.com") :
                print("missing @gmail.com!!!⭐")
            rows = cursor.execute("SELECT cust_id ,email FROM Customers WHERE email = ?", (email,))
            t = rows.fetchall()
            cust_email = t[0][1]
        except:
            print("email does not exist!")
            return

        get_email=cursor.execute(
                   f'select cust_id,email from Customers where email = "{email}"')
        t : list[tuple]=get_email.fetchall() # [(id,email),]
        for i in t:
            if email == i[1]:
                x_id = i[0]
                flag = True
        if not flag:
            print("wrong email !")
            return
        acc_type = input("enter acc type (savings/current) : ")
        amt = int(input("enter amt : "))

        cursor.execute(
                    '''
                    INSERT INTO Accounts (cust_id, acc_type, balance)
                    VALUES (?, ?, ?)
                    ''',
                    (x_id, acc_type, amt)
                )

      
        conn.commit()
        cursor.close()
        conn.close()
        
    def delete_account(self):
        conn = sqlite3.connect('bank.db')
        cursor = conn.cursor()

        acc_num = int(input("Enter your account number : "))

        try:
            rows = cursor.execute("SELECT acc_id, cust_id FROM Accounts WHERE acc_id = ?", (acc_num,))
            t = rows.fetchall()
            cust_id = t[0][1]
        except:
            print("Invalid account number!")
            cursor.close()
            conn.close()
            return
        cursor.execute(
        "DELETE FROM Accounts WHERE acc_id = ?",
        (acc_num,))
        print("deleted successfully !")
        
        conn.commit()
        cursor.close()
        conn.close()

    def check_account(self):
        conn = sqlite3.connect('bank.db')
        cursor = conn.cursor()

        acc_num = int(input("Enter your account number : "))
        try:
            rows = cursor.execute("SELECT * FROM Accounts WHERE acc_id = ?", (acc_num,))
            t = rows.fetchall()
            cust_id = t[0][1]




        except:
            print("Invalid account number!")
            cursor.close()
            conn.close()
            return
        for i in t :
            print(
                    f"Account No.: {i[0]}\n"
                    f"Customer Id: {i[1]}\n"
                    f"Type: {i[2]}\n"
                    f"Balance: {i[3]}\n"
                   
                )
        
        
        conn.commit()
        cursor.close()
        conn.close()



    def amt_deposite(self):
        conn = sqlite3.connect('bank.db') # connect to an existing db or create a new one
        cursor=conn.cursor()

        amt = int(input("Enter amt :" ))
        curr_date = (input("Enter date 'yyyy-mm-dd' :" ))
        flag = False
        x_id=0
        acc_num = int(input("enter acc_id to deposite : "))
        rows=cursor.execute(
                   f'select acc_id  from Accounts where acc_id = {acc_num}')
        t : list[tuple]=rows.fetchall() # [(acc_id,),]
        print("amt_deposite -> ",t)
        for i in t:
            if acc_num == i[0]:
                # x_id = i[0]
                flag = True
        if not flag:
            print("wrong acc_id !")
            return
        cursor.execute(
                    '''
                    INSERT INTO Transactions (acc_id, trans_type, amount,date)
                    VALUES (?, ?, ?,?)
                    ''',
                    (acc_num, "deposite", amt , curr_date)
                )
        print("done !")
        # get acct
        row_acc=cursor.execute(
                   f'select acc_id,balance from Accounts where acc_id = {acc_num}')
        t_row_acc = row_acc.fetchall() # [(acc_id , cust_id),]
        get_cust_bal :int =t_row_acc[0][1] # bal

        updated_bal = amt+get_cust_bal

        # update bal in acct
        cursor.execute(
                   f'update Accounts set balance = {updated_bal} where acc_id = {acc_num}') # [(acc_id , cust_id),]
        print("balance updated !")
        conn.commit()
        cursor.close()
        conn.close()

        
    def amt_withdraw(self):
        conn = sqlite3.connect('bank.db') # connect to an existing db or create a new one
        cursor=conn.cursor()

        amt = int(input("Enter amt :" ))

        curr_date = (input("Enter date 'yyyy-mm-dd' :" ))
        flag = False
        x_id=0
        acc_num = int(input("enter acc_id to deposite : "))
        rows=cursor.execute(
                   f'select acc_id  from Accounts where acc_id = {acc_num}')
        t : list[tuple]=rows.fetchall() # [(acc_id,),]
        print("amt_deposite -> ",t)
        for i in t:
            if acc_num == i[0]:
                # x_id = i[0]
                flag = True
        if not flag:
            print("wrong acc_id !")
            return
        cursor.execute(
                    '''
                    INSERT INTO Transactions (acc_id, trans_type, amount,date)
                    VALUES (?, ?, ?,?)
                    ''',
                    (acc_num, "withdraw", amt , curr_date)
                )
        # print("done !")
        # get acct
        row_acc=cursor.execute(
                   f'select acc_id,balance from Accounts where acc_id = {acc_num}')
        t_row_acc = row_acc.fetchall() # [(acc_id , cust_id),]
        get_curr_bal :int =t_row_acc[0][1] # bal
        
        if amt > get_curr_bal:
            print("Oos!!. Withdrawal Fail. Your current balance is too.")
            return
             
        updated_bal =   get_curr_bal-amt
        

        # update bal in acct
        cursor.execute(
                   f'update Accounts set balance = {updated_bal} where acc_id = {acc_num}') # [(acc_id , cust_id),]
        print("balance updated !")
        conn.commit()
        cursor.close()
        conn.close()

    def transaction_history(self):
        conn = sqlite3.connect('bank.db') # connect to an existing db or create a new one
        cursor=conn.cursor()
        acc_num = int(input("enter your account number : "))
        try:
            rows=cursor.execute(
                    f'select acc_id  from Accounts where acc_id = {acc_num}')
            t : list[tuple]=rows.fetchall() # [(acc_id,),]
            num = t[0][0]
            print(num)
        except:
            print("invalid acct number !")
            return
        
        rows = cursor.execute(
                    f'select *  from Transactions where acc_id = {acc_num}'
                ) 
        user_info = rows.fetchall()
        # print(f"trans_id    |   acc_id   |   trans_type  |   amount  |   date")
        for i in user_info:
            if i[2] == 'deposite':
                print(f"Transaction Id : {i[0]}    Account No. : {i[1]}   Type : {i[2]}  Amount : +{i[3]}  Date : {i[4]}")
            if i[2] == 'withdraw':
                print(f"Transaction Id : {i[0]}    Account No. : {i[1]}   Type : {i[2]}  Amount : -{i[3]}  Date : {i[4]}")
            print()
        

        conn.commit()
        cursor.close()
        conn.close()

    def check_cuurent_bal(self):
        conn = sqlite3.connect('bank.db') # connect to an existing db or create a new one
        cursor=conn.cursor()
        acc_num = int(input("enter your account number : "))
        try:
            rows=cursor.execute(
                    f'select acc_id,balance  from Accounts where acc_id = {acc_num}')
            t : list[tuple]=rows.fetchall() # [(acc_id,),]
            curr_bal = t[0][1]
            print(f"Current Balalce : {curr_bal}")
        except:
            print("invalid acct number !")
            return
        
        rows = cursor.execute(
                    f'select *  from Transactions where acc_id = {acc_num}'
                ) 
        user_info = rows.fetchall()
        
        

        conn.commit()
        cursor.close()
        conn.close()
        


        