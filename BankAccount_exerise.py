class BankAccount:
    def __init__(self, name , balance=0):
        self.name = name #attribute
        self.balance = balance #attribute

    def deposit(self,amount):
        self.balance +=amount
        print(f"Deposited {amount}.name : {self.name} New balance: {self.balance} ", )

    def withdraw(self,amount):
        if amount > self.balance:
            print("not enough amount ")
        else:
            self.balance -= amount
            print(f"withdraw {amount}.name : {self.name}  New balance {self.balance} ")

    def show_balance(self):
        print(f"account houlder :{self.name}, balance {self.balance}")



# Step 2: Create Two Accounts
acc1 = BankAccount("Alice", 1000)
acc2 = BankAccount("Bob", 500)

# test deposit and withdraw
acc1.deposit(300)
acc1.withdraw(200)
acc1.show_balance()

# test deposit and withdraw
acc2.deposit(150)
acc2.withdraw(800)
acc2.show_balance()
