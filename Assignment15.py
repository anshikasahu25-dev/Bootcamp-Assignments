
# Session 15 - Assignment -

# Write a calculator that asks for two numbers and divides them,
#  handling invalid input and division by zero separately, with a finally message that always prints.


try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    result = num1 / num2

    print("Result:", result)

except ValueError:
    print("Invalid input! Please enter numbers only.")

except ZeroDivisionError:
    print("Cannot divide by zero.")

finally:
    print("Calculator program finished.")
