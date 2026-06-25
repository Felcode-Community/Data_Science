<<<<<<< HEAD
# bank system to help account check their balances

# class - plan or a design used to create an object/ blueprint/template

# attributes/characteristics/features
# behaviors/actions/methods

class Bank():
    def __init__(self, balance):
        self.user_balance = balance

    # create methods
    def deposit(self, amount):
        self.user_balance += amount # is also same as self.user_balance = self.user_balance + amount

    def show_balance(self):
        
        return f"Account balance is ${self.user_balance}"


# objects 

shirlyn = Bank(110000)
shirlyn.deposit(2300)
print(shirlyn.show_balance())

=======
# taking the input from user
username = input("Enter your name: ")

name = "Data"

while name == username:
    print("Welcome home")
    break
>>>>>>> origin/master
