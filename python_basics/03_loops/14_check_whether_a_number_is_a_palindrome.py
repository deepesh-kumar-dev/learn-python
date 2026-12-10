number = int(input("Enter a number to check if it is a palindrome: "))

string_number = str(number)
for digit_position in range(len(string_number)):
    if string_number[digit_position] != string_number[len(string_number) - 1 - digit_position]:
        print(f"{number} is not a palindrome.")
        break
else:
    print(f"{number} is a palindrome.")
    