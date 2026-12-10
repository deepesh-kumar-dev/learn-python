number1 = float(input("Enter the first number: "))
number2 = float(input("Enter the second number: "))

print("Before swapping:")
print("First number:", number1)
print("Second number:", number2)

third_variable = number1
number1 = number2
number2 = third_variable

print("After swapping:")
print("First number:", number1)
print("Second number:", number2)