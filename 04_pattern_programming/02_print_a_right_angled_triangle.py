number = int(input("Enter a number to print right-angled triangle: "))

for i in range(1, number + 1):
    for j in range(1, i + 1 ):
        print("*", end=" ")
    print()  # Move to the next line after each row