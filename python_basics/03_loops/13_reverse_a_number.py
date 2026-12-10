number = int(input("Enter a number to print its reverse: "))

reverse_number = 0
for digit in str(number)[::-1]:
    reverse_number = reverse_number * 10 + int(digit)

print(f"The reverse of {number} is: {reverse_number}")
