numbers = [12, 7, 25, 30, 41, 58, 63, 76, 89, 100]

even_numbers = []
for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)

print("Original list:", numbers)
print("Even numbers:", even_numbers)
