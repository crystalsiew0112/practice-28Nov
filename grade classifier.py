# Ask user to input multiple scores
scores = input("Please key in scores (e.g. 90,80,75,60): ")



# Create an empty list to store grades
grades = []

# Iterate through each score
for score in scores:
    score = float(score)

    if score >= 90:
        grades.append("A")
    elif score >= 80:
        grades.append("B")
    elif score >= 70:
        grades.append("C")
    elif score >= 60:
        grades.append("D")
    else:
        grades.append("F")

# Print each student's score and grade
for i in range(len(scores)):
    print(f"Score: {float(scores[i]):.1f} | Grade: {grades[i]}")