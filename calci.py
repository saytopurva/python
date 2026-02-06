#create a calculator by taking 2 numbers as input and perform basic operations like add, sub, mul, div by using oops concept 

class Calculator: # Calculator class to perform basic arithmetic operations
    def __init__(self, num1, num2):# Initialize with two numbers    
        self.num1 = num1 # First number
        self.num2 = num2# Second number

    def add(self):# Addition operation
        return self.num1 + self.num2# Subtraction operation

    def subtract(self):# substraction operation
        return self.num1 - self.num2# Multiplication operation

    def multiply(self):# multiplication operation
        return self.num1 * self.num2# Division operation

    def divide(self):# division operation
        if self.num2 != 0:# Check for division by zero
            return self.num1 / self.num2# Division operation
        else:# Handle division by zero
            return "Error! Division by zero."# Division operation


# ---- Main Program ----
a = int(input("Enter first number: "))# Second number
b = int(input("Enter second number: "))# First number

calc = Calculator(a, b)# Create Calculator object

print("Addition:", calc.add())# Addition operation
print("Subtraction:", calc.subtract())# Subtraction operation
print("Multiplication:", calc.multiply())# Multiplication operation
print("Division:", calc.divide())# Division operation
