import csv


with open("stu.csv", newline="") as file:

    reader = csv.DictReader(file)


    passed = [
        row for row in reader
        if float(row["MARKS"]) >= 40
    ]


with open("passed.csv", "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["S.NO", "NAME", "MARKS"]
    )

    writer.writeheader()

    
    writer.writerows(passed)

print("Report created successfully!")