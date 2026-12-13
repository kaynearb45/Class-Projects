# Module 7 - Python Loops
# This program checks 15 numbers and displays whether each number is odd or even.

# Create a list containing 15 numbers.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]

# Go through each number in the list.
for number in numbers:
    # A number is even when the remainder after division by 2 is 0.
    if number % 2 == 0:
        print(str(number) + " is even")
    else:
        print(str(number) + " is odd")
