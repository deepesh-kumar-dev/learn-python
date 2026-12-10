my_string = input("Enter a string: ")

reversed_string = my_string[::-1]

if my_string == reversed_string:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")