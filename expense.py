class Expenses :
    def __init__(self , expense_id , description , category , amount , date ) :
        self.expense_id = expense_id 
        self.description = description 
        self.category = category
        self.amount = amount 
        self.date = date

    def display_expense_details(self) :
        print("expense id :",self.expense_id)
        print("description : ",self.description)
        print("category :",self.category)
        print("amount :  ₹",self.amount)
        print("date : ",self.date,"\n") 