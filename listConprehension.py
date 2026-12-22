numbers = [1,2,3,4,5]

result = []

for x in numbers:
    result.append(x*2)

print(result)

result1 = [x*2 for x in numbers]
print(result1)

employees = [
    {"name": "Arun", "salary": 20000},
    {"name": "Arjun", "salary": 60000},
    {"name": "Deva", "salary": 50000},
    {"name": "Arvind", "salary": 80000},
]

names = [emp["name"] for emp in employees]
print(names)

result2 = [emp["name"] for emp in employees if emp["salary"] > 50000]
print(result2)

result3 = ["Even" if x%2 == 0 else "ODD" for x in numbers]
print(result3)