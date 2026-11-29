numbers = [10,20,30,40,50]
result= list()

for i in range(len(numbers)-1, -1, -1):
    result.append(numbers[i])


print(result)