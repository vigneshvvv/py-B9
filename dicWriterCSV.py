import csv

employees = [
    {"name": "Arun", "salary": 20000},
    {"name": "Arjun", "salary": 60000},
    {"name": "Deva", "salary": 50000},
    {"name": "Arvind", "salary": 80000},
]
with open("studentData.csv", "w", newline="") as file:
    fields = ["name", "salary"]

    writer = csv.DictWriter(file, fieldnames= fields)
    writer.writeheader()
    writer.writerow({"name": "Arun", "salary": 20000})
    writer.writerow({"name": "Arjun", "salary": 60000})