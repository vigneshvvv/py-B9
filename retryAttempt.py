userName = "Vignesh"
password = "Vignesh"

attempts = 1

while attempts < 4:

    userNameN = input("Enter your userName: ")
    passwordN = input("Enter your password: ")

    if userNameN == userName and passwordN == password:
        print("Login successful")
        break
    else:
        # print("Either userName or password incorrect. attempts remaining", 3-attempts)
        print(f"Either userName or password incorrect.{3-attempts} attempts remaining")
        attempts+=1

if attempts == 4:
    print("Maximum attempts reached")