# TASK 4: Name Reverser

names = []

# Ask the user to enter 5 names
for i in range(5):
    name = input(f"Enter name {i + 1}: ")
    names.append(name)

# Display names in reverse order
print("\n--- NAME REVERSER ---")
print("Original Names:", names)
print("Names in Reverse Order:", names[::-1])

# Display names in alphabetical order
print("Names in Alphabetical Order:", sorted(names))
