number = int(input("Enter a number to check if it is an Armstrong number: "))
total_digits = len(str(number))
armstrong_sum = 0
for digit in str(number):
    armstrong_sum += int(digit) ** total_digits

if armstrong_sum == number:
    print(f"{number} is an Armstrong number.")
else:
    print(f"{number} is not an Armstrong number.")