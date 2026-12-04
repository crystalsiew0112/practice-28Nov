## Grade Classifier
scores = input("Please key in scores (e.g. 90,80,75,60): ")


grades = []

# To loop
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


for i in range(len(scores)):
    print(f"Score: {float(scores[i]):.1f} | Grade: {grades[i]}")
