size = int(input("Enter the size of the pyramid: "))

for i in range(size):
    for j in range(size - i - 1):
        print(" ", end="")  # Print spaces for left padding
    for k in range(2 * i + 1):
        print("*", end="")  # Print stars for the pyramid
    print()  # Move to the next line after each row