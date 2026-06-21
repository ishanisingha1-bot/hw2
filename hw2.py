list = [1, 2, 3, 4, 5, 6]


even_squares = [num ** 2 for num in list if (num ** 2) % 2 == 0]
odd_squares = [num ** 2 for num in list if (num ** 2) % 2 == 1]

print("Even Squares:", even_squares)
print("Odd Squares:", odd_squares)
