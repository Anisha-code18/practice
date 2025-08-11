import matplotlib.pyplot as plt
students=["Alice","Bob","Charlie","David","Eva","Frank","Grace","Hannah"]
math_scores=[88,72,95,68,80,85,91,77]
science_scores=[90,78,88,65,82,89,94,73]
study_hours=[5,3,6,2,4,5,7,3]

plt.scatter(math_scores,science_scores,c='red')
plt.title('scatter plot for maths vs science scores')
plt.xlabel('math_scores')
plt.ylabel('science_scores')
plt.tight_layout()
plt.show()
