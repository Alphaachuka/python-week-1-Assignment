# ask user to input two numbers

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the Second number: "))

# Ask the user to input mathematical operatio

mathematical_operation = input("Enter an operation (+, -, *, /): ")


if mathematical_operation == '+':
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")
elif mathematical_operation == "-":
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")
elif mathematical_operation == '*':
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")
elif mathematical_operation == "/":
    if num2 != 0:
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
    else:
        print("Division by zero is not allowed.")



         
         





