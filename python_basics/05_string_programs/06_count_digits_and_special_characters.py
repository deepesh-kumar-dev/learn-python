my_string = input("Enter a string: ")

digit_count = 0
special_char_count = 0

for char in my_string:
    if char.isdigit():
        digit_count += 1
    elif not char.isalnum():
        special_char_count += 1

print("The number of digits in the string is:", digit_count)
print("The number of special characters in the string is:", special_char_count)