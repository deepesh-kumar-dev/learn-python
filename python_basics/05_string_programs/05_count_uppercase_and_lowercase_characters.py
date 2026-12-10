my_string = input("Enter a string: ")

uppercase_count = 0
lowercase_count = 0

for char in my_string:
    if char.isalpha():
        if char.isupper():
            uppercase_count += 1
        elif char.islower():
            lowercase_count += 1

print("The number of uppercase characters in the string is:", uppercase_count)
print("The number of lowercase characters in the string is:", lowercase_count)