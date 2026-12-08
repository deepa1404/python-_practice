import csv

with open("stu.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)