userName = "Vignesh"
password = "Vignesh"

attempts = 1

while attempts > 0:
    if attempts == 4:
        print("Maximum attempts reached")
        break

    userNameN = input("Enter a userName: ")
    passwordN = input("Enter password: ")

    if userName == userNameN and passwordN == password:
        print("login successful")
        break
    else:
        print(f"Either username or password incorrect. remaining attempts {3-attempts}")
        attempts +=1
        