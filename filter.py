employees = [
    {"name": "Arun", "salary": 20000},
    {"name": "Arjun", "salary": 60000},
    {"name": "Deva", "salary": 50000},
    {"name": "Arvind", "salary": 80000},
]

result = []

for em in employees:
    if em["salary"] > 50000:
        result.append(em)


print(result)


output = filter(lambda emp: emp["salary"] > 50000, employees)
print(list(output))

names = []

for emp in employees:
    names.append(emp["name"])

print(names)



resultN = map(lambda emp: emp["name"], employees)
print(list(resultN))

result2 = sorted(employees, key= lambda emp: emp["salary"])
print(list(result2))

result3 = sorted(employees, key= lambda emp: emp["salary"], reverse=True)
print(list(result3))


result4 = max(employees, key=lambda emp: emp["salary"])
print(result4)

result5 = min(employees, key=lambda emp: emp["salary"])
print(result5)

result6 = any(emp["salary"] > 80000 for emp in employees)
print(result6)

result7 = all(emp["salary"] <= 80000 for emp in employees)
print(result7)


result8 = map(lambda emp: {**emp, "Bonus": emp["salary"]*1.50}, employees)
print(list(result8))