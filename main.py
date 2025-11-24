from services.manager import BankManager

def main():
    print("=========================== Welcome To AsianBank.com ========================")
    manager = BankManager()

    while True:
        print("1. Create Customer")
        print("2. Display all  Customers")
        print("3. search Customer profile")
        print("4. delete Customer by id")
        print("5. update Customer by id")
        print("6. create account")
        print("7. deposite amt")
        print("8. withdraw amt")
        print("9. display transaction history")
        print("10. check cuurent Balance")
        print("11. del account")
        print("12. check acct details")
        # print("2. Display Students")
        # print("3. Remove Student")
        # print("4. Update Student")
        # print("5. Search Student")
        print("0. Exit")
        print()
        choice = input("Enter your choice from 0-10: ")

        if choice == "1":
            manager.add_customer()
        elif choice == "2":
            manager.display_customers()
        elif choice == "3":
            manager.search_customer_profile()
        elif choice == "4":
            manager.del_customer_by_id()
        elif choice == "5":
            manager.update_customer_account()
        elif choice == "6":
            manager.create_account()
        elif choice == "7":
            manager.amt_deposite()
        elif choice == "8":
            manager.amt_withdraw()
        elif choice == "9":
            manager.transaction_history()
        elif choice == "10":
            manager.check_cuurent_bal()
        elif choice == "11":
            manager.delete_account()
        elif choice == "12":
            manager.check_account()
        elif choice == "0":
            print("Thank You. Please Visit Again!")
            break
        else:
            print("Invalid choice, please try again.\n")



if __name__ == '__main__':
    main()