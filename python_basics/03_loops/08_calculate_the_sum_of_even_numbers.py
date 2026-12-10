n = int(input("Enter the value of N to get the sum of first N even numbers: "))
sum_of_even_numbers = 0

for i in range(2, n * 2 + 1, 2):
    sum_of_even_numbers += i

print(f"The sum of first {n} even numbers is: {sum_of_even_numbers}")