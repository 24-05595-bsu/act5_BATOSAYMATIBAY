grades = []

# Ask the user to enter 5 quiz scores
for i in range(5):
    score = float(input(f"Enter quiz score {i + 1}: "))
    grades.append(score)

# Sort the grades
grades.sort()

# Calculate the average
average = sum(grades) / len(grades)

# Display the results
print("\n--- GRADE LIST ANALYZER ---")
print("Sorted Grades:", grades)
print("Highest Score:", grades[-1])
print("Lowest Score:", grades[0])
print("Average Score:", round(average, 1))
