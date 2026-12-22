from expense import Expenses 
from file_handling import save_expense_data , load_expense_data , update_expense_data
from validation import get_validation_amount


def add_expense() :
         
         expense_id = int(input("enter the expense id :"))
         description = input("enter the description :")
         category = input("enter the category : ")
         amount = get_validation_amount("enter the amount : ")
         date = input("enter the date : ")

         exp = Expenses(expense_id , description , category , amount , date)

         save_expense_data(exp)
    
    
         print("\nexpense details added successfully...")
          

def view_expenses() :

     expense1 = load_expense_data()

     if not  expense1 :
          print("no records found..")
          return

     print("\n all expenses..")

     for i in expense1 :
          i.display_expense_details()

def search_expense() :

     expense2 = load_expense_data()

     search_id = int(input("\nenter the expense id to search :"))

     for i in expense2 :
          if i.expense_id == search_id :
              print("\nexpense record found!..")
              i.display_expense_details()
              return
          
     print("expense not found...")
     
def update_expense() :

     expense3 = load_expense_data()
     update_id = int(input("enter the expense id to update : "))

     for i in expense3 :
          if i.expense_id  == update_id :
               print("\n the expense record is found!..")
               print("enter the new details..")

               i.description = input("enter the new description :")
               i.category = input("enter the new category : ")
               i.amount = get_validation_amount("enter the new amount :")
               i.date = input("enter the new date : ")

               print("the expense record is updated !...")
               update_expense_data(expense3)
               return
     print("invalid expense id...")

def delete_expense() :

     expense4 = load_expense_data()
     delete_id = int(input("enter the expense id to delete :"))

     for i in expense4 :
          if i.expense_id == delete_id :
               print("\n expense record found!..")
               i.display_expense_details()
               confirm = input("\n are you sure you want to delete this record (yes/no) : ")
               if confirm == "yes" :
                    expense4.remove(i)
                    update_expense_data(expense4)
                    print("the expense record is deleted succesfully...")
                    return

     print("invalid expense id!...") 

def set_monthly_budget() :
     budget = float(input("enter the monthly budget : "))

     print("the monthly budget has been set successfully...")
     print("the monthly budget is: ₹",budget)

def calc_total_expense() :
     expense5 = load_expense_data()
     total = 0

     for i in expense5 :
          total = total + i.amount
     print("the total expense is : ₹",total )

def category_wise_total() :
     expense5 = load_expense_data()

     category_amount = {}

     for i in expense5 :
          category = i.category.strip().lower()
          if category in category_amount :
               category_amount[category] += i.amount

          else :
               category_amount[category] = i.amount
     for category , amount in category_amount.items() :
          print(category,": ₹",amount)   

               