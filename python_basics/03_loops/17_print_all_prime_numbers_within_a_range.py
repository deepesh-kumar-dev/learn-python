number_range = int(input("Enter the range to print all prime numbers: "))
print(f"Prime numbers between 1 and {number_range} are:")

for number in range(2, number_range + 1):
    for i in range(2, number//2 + 1):
        if number % i == 0:
            break
    else:
        print(number)