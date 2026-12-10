number = int(input("Enter a number to print square star pattern: "))

for i in range(number):
    for j in range(number):
        print("*", end=" ")
    print()  # Move to the next line after each row 