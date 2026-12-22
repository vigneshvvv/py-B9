import csv

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["id", "name", "marks", "department"])
    writer.writerow([1, "Arun", 430, "ECE"])
    writer.writerow([2, "Bala", 480, "EEE"])
    writer.writerow([3, "Venkat", 380, "IT"])

print("written successfully")