def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    try:
        Div = a / b
        return Div
    except ZeroDivisionError:
        return "You can't put 0 as the denometer."
def square(S):
    return S ** 2
Choice = input("Enter what you want to do:\n A) Addition\n B) Subtraction\n C) Multiplication \n D) Division \n E) Square\n")
if Choice == "E" or Choice == "e":
    try:
        S = int(input("Enter the number you want to square: "))
        result = square(S)
        print("The anwser is:", result)
    except ValueError:
        print("You must enter a number. Not any other characters.")
else:
    try:
        no1 = int(input("Enter your first number: "))
        no2 = int(input("Enter your second number: "))
        if Choice == "A" or Choice == "a":
            result = add(no1, no2)
            print("The anwser is:", result)
        elif Choice == "B" or Choice == "b":
            result = subtract(no1, no2)
            print("The anwser is:", result)
        elif Choice == "C" or Choice == "c":
            result = multiply(no1, no2)
            print("The anwser is:", result)
        elif Choice == "D" or Choice == "d":
            result = divide(no1, no2)
            print("The anwser is:", result)
    except ValueError:
        print("You have to enter number, not any other characters.")
        
        
    
    
