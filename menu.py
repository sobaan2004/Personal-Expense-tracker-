from operations import add_expense , view_expenses , search_expense , update_expense , delete_expense , set_monthly_budget , calc_total_expense , category_wise_total
while True :

    print("====****PERSONAL EXPENSE TRACKER SYSTEM****====\n")
    print("1.Add expense")
    print("2.view all expenses")
    print("3.search expense ")
    print("4.update expense ")
    print("5.delete expense ")
    print("6.set monthly budget")
    print("7.calculate total expense")
    print("8.category wise expense summary ")

    choice = (input("\nenter the choice :"))

    if choice == "1" :
        add_expense()

    elif choice == "2" :
        view_expenses()

    elif choice == "3" :
        search_expense()

    elif choice == "4" :
        update_expense()

    elif choice == "5" :
        delete_expense()

    elif choice == "6" :
        set_monthly_budget()

    elif choice == "7" :
        calc_total_expense()

    elif choice == "8" :
        category_wise_total()

    else :
        print("invalid option  please try again..")
