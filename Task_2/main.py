# create class
class Calculator:
    def __init__(self, num1,num2):
        self.num1 = num1
        self.num2 = num2
    # create methods for addition, subtraction, multiplication and division
    def add(self):
        print(f"Addition of {self.num1} and {self.num2} is:{self.num1 + self.num2}")
    def sub(self):
        print(f"Subtraction of {self.num1} and {self.num2} is:{self.num1 - self.num2}")
    def mul(self):
        print(f"Multiplication of {self.num1} and {self.num2} is: {self.num1 * self.num2}")
    def div(self):
        if self.num2 == 0:
            print("Division by zero is not possible")
        else:
            print(f"Division of {self.num1} and {self.num2} is: {self.num1 / self.num2}")
    # create a method to show all results
    def show_all(self):
        self.add()
        self.sub()
        self.mul()
        self.div()

# step 1 Take input from user at the start 
try:
    user_num1 = float(input("Enter First Number"))
    user_num2 = float(input("Enter Second Number"))
except ValueError:
    print("Invalid input! Please enter a valid number")
    exit()
    
# create an object of the class
calc1 = Calculator(12,6)
calc2 = Calculator(user_num1, user_num2)

# show result
print("Result object 12 and 6")
calc1.show_all()
print("Result object user input")
calc2.show_all()
   