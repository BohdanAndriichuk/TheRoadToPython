numbers = [3, 7, 2, 9, 4, 6, 1]
sum_even = 0

for i in numbers:
    if i % 2 == 0 and i != 0:
        sum_even += i
print("The sum of even numbers is:", sum_even)