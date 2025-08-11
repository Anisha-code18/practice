import matplotlib.pyplot as plt
students=["Alice","Bob","Charlie","David","Eva","Frank","Grace","Hannah"]
math_scores=[88,72,95,68,80,85,91,77]
science_scores=[90,78,88,65,82,89,94,73]
study_hours=[5,3,6,2,4,5,7,3]

plt.bar(students,study_hours,color='purple')
plt.title("Study hours per student")
plt.xlabel('students')
plt.ylabel('study_hours')
plt.xticks(rotation=90)
plt.show()