
numbers = [10, 20, 31, 42, 57, 65, 72, 89, 99, 102]

number_is_even = lambda x: x % 2 == 0

evenumber_squares = [x**2 for x in numbers if number_is_even(x)]

print("Squares of even numbers:", evenumber_squares)
