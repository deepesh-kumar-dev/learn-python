my_string = input("Enter a string: ").lower()

if my_string == my_string[::-1]:
    print("Provided string is palendrom.")
else:
    print("Provided string is not palendrom.")
