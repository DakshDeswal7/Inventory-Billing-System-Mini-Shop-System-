try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    result = num1 / num2
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero")

except ValueError:
    print("Error: PLease enter valid numbers")


class NegativeNumberError(Exception):
    pass

try:
    num = int(input("Enter a positive number: "))

    if num < 0:
        raise NegativeNumberError("Negative numbers are not allowed")
    
    print("You entered:", num)

except NegativeNumberError as e:
    print("Custom Error:", e)

except ValueError:
    print("Error: Invalid input")


try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise Exception("Age must be 18 or above")
    
    print("Access granted")

except Exception as a:
    print("Error:",a)