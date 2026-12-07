# TASK 3: Even Numbers Filter

# Original list of 10 integers
numbers = [12, 7, 24, 9, 16, 3, 30, 11, 8, 5]

# Create a new list for even numbers
even_numbers = []

# Check each number
for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)

# Display both lists
print("--- EVEN NUMBERS FILTER ---")
print("Original List:", numbers)
print("Even Numbers:", even_numbers)