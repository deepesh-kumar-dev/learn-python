size = int(input("Enter the size of the inverted pyramid: "))

for i in range(size, 0, -1):
    for j in range(size - i):
        print(" ", end="")  # Print spaces for left padding
    for k in range(2 * i - 1):
        print("*", end="")  # Print stars for the inverted pyramid
    print()  # Move to the next line after each row
