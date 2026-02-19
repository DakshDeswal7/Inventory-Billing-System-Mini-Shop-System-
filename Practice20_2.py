import matplotlib.pyplot as plt
import seaborn as sns

students = ["Daksh", "Om", "Ajay", "Jai"]
marks = [99, 78, 87, 92]

plt.plot(students, marks)
plt.title("Students Marks - Line Plot")
plt.xlabel(students)
plt.ylabel(marks)
plt.show()

plt.bar(students, marks)
plt.title("Students Marks - Bar Plot")
plt.xlabel(students)
plt.ylabel(marks)
plt.show()

plt.scatter(students, marks)
plt.title("Students Makrs - Scatter Plot")
plt.xlabel(students)
plt.ylabel(marks)
plt.show()

sns.histplot(marks)
plt.title("Marks Histogram")
plt.xlabel(marks)
plt.show()

sns.boxenplot(y=marks)
plt.title("SNS Box Plot")
plt.show()

sns.barplot(x=students , y=marks)
plt.title("SNS Bar Plot")
plt.show()