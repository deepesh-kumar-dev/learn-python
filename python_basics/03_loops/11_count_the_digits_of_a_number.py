number = int(input("Enter a number to calculate its digit count: "))

digit_count = 0
for digit in str(number):
    digit_count += 1

print(f"The number of digits in {number} is: {digit_count}")