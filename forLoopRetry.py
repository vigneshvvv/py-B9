userName = "Vignesh"
password = "Vignesh"

attempts = 1

for i in range(3):
    userNamen  =input("Enter your username: ")
    passwordN = input("Enter your password: ")

    if userNamen == userName and password == passwordN:
        print("Login successful")
        break
    else:
        print("Either userName or password incorrect.")
        attempts += 1


if attempts == 4:
    print("max attempt reached")