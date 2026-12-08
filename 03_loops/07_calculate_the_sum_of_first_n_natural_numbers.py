nth_term = int(input("Enter the value of N to get the sum of first N natural numbers: "))
sum_of_natural_numbers = 0

for i in range(1, nth_term + 1):
    sum_of_natural_numbers += i

print(f"The sum of first {nth_term} natural numbers is: {sum_of_natural_numbers}")