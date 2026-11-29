# for varName in range(start, end)

# for i in range(0,9):
#     print(i)

# for i in range(0,9,2):
#     print(i)


# for i in range(4,9):
#     print(i)

# for i in range(10, -1, -1):
#     print(i)

numbers = [10,20,30,40,50,60]

# for i in range(0, len(numbers)):
#     print(numbers[i])

# for i in range(len(numbers)-1, -1, -1):
#     print(numbers[i])

# for i in numbers:
#     print(i)

lst = [1,2,3,4,5,6,7,8]

# number%2 == 0

# for num in lst:
#     if num %2 == 0:
#         print(num)

for i in lst:
    if i == 2:
        print("number exist")
        # break
        continue

    print(i)
