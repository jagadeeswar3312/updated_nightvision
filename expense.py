from abc import ABC,abstractmethod

class ExpenseTrackerBase(ABC):
    @abstractmethod
    def add_expense(self,expense):
        pass 
    
    @abstractmethod
    def show_expense(self):
        pass 

    @abstractmethod
    def total_expenses(self):
        pass 


class Expense:
    def __init__(self,amount,category,description):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")
        self.amount = amount
        self.category = category
        self.description = description 
        
class Expense_Tracker(ExpenseTrackerBase):
    def __init__(self):
        self.expenses = []
    
    def add_expense(self,expense):
        self.expenses.append(expense)
        print("Expense Added succsessfully")
        
    def show_expense(self):
        if not self.expenses:
            print("No expenses added")
            return
        for exp in self.expenses:
            print(f"{exp.category} || {exp.amount} || {exp.description}")
        print("Completed")
    def total_expenses(self):
        total = 0
        for exp in self.expenses:
            total += exp.amount 
        print(f"The total expense in your history is {total}")

Tracker : ExpenseTrackerBase = Expense_Tracker()

while(True): 
    print("1.Add expenses")
    print("2.show expenses")
    print("3.Total expenses")
    print("4. Exit")
    
    choice = int(input("Choose you option please: "))
    
    if choice == 1:
        try:
            amount = float(input("Enter Amount: "))
            category = input("Enter category: ")
            description = input("Enter description: ")
            expense = Expense(amount,category,description)
            Tracker.add_expense(expense)
        except ValueError as ve:
            print(f"Error {ve}")
    elif(choice == 2):
        Tracker.show_expense()
    elif(choice == 3):
        Tracker.total_expenses()
    elif(choice == 4):
        print("Good Bye !!!")
        break 
    else:
        print("wRONG choice")
    


        
        
        
        
        
        