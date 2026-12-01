numbers = (10,20,10,30,40)

print(numbers[1])
print(numbers[-1])

print(numbers.count(10))

print(numbers.index(30))

print(len(numbers))

print(max(numbers))

print(min(numbers))

print(sum(numbers))

result = sorted(numbers)
print(result)

print(sorted(numbers, reverse=True))

# numbers[1] = 15

lst = list(numbers)
lst[1] = 15
numbers = tuple(lst)
print(numbers)