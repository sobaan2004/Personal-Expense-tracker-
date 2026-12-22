from expense import Expenses 

FILE_NAME = "expense_data.txt"

def save_expense_data(exp) :

    with open(FILE_NAME , "a") as file :
            file.write(
                f"{exp.expense_id} , {exp.description} , {exp.category} , {exp.amount} , {exp.date}\n"
            )
            return

def load_expense_data() :

    expense_list1 = []

    try :
        
        with open(FILE_NAME , "r") as file1 :
            
            for i in file1 :
                
                data = i.strip().split(",")
                exp1 = Expenses(
                int(data[0]) ,
                data[1] ,
                data[2] ,
                float(data[3]) ,
                data[4]
                )

                expense_list1.append(exp1)

    except FileNotFoundError :
        pass

    return expense_list1 

def update_expense_data(expenses) :

         with open(FILE_NAME , "w") as file2 :
             for i in expenses :
                 file2.write(f"{i.expense_id} , {i.description} , {i.category} , {i.amount} , {i.date}\n")
