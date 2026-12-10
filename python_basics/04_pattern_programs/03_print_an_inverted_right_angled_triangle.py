number = int(input("Enter a number to print inverted right-angled triangle: "))

for i in range(number, 0, -1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()  # Move to the next line after each row