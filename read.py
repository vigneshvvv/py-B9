with open("students.txt", "r") as file:
    # data = file.read()
    # print(data)

    for line in file:
        print(line.strip())