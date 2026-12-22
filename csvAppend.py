import csv

with open("studentData.csv", "a", newline="") as file:
    fields = ["name", "salary"]
    writer = csv.DictWriter(file, fieldnames=fields)

    writer.writerow({"name": "Deva", "salary": 50000})