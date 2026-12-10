number = int(input("Enter a number to calculate its digit sum: "))

digit_sum = 0

for digit in str(number):
    digit_sum += int(digit)

print(f"The sum of digits in {number} is: {digit_sum}")