n = int(input("Enter the value of N to get the sum of first N odd numbers: "))
sum_of_odd_numbers = 0

for i in range(1, n*2, 2):
    sum_of_odd_numbers += i

print(f"The sum of first {n} odd numbers is: {sum_of_odd_numbers}")