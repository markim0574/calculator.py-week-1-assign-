# Simple calculator program

try:
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
except ValueError:
    print("Error: Please enter valid numbers.")
    exit()

operation = input("Enter operation (+, -, *, /): ")
result = None

if operation == '+':
    result = num1 + num2
elif operation == '-':
    result = num1 - num2
elif operation == '*':
    result = num1 * num2
elif operation == '/':
    if num2 != 0:
        result = num1 / num2
    else:
        print("Error: Division by zero.")
        exit()
else:
    print("Invalid operation.")
    exit()

if result is not None:
    print(f"{num1} {operation} {num2} = {result}")
