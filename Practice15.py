import csv

data = [
    ["Name", "Age", "City"],
    ["Daksh", 22, "Delhi"],
    ["Ajay", 24, "Pune"]
]

file = open("students.csv", "w", newline="")
writer = csv.writer(file)
writer.writerows(data)
file.close()

file = open("students.csv", "r")
reader = csv.reader(file)

for row in reader:
    print(row)

file.close()