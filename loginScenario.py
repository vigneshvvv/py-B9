users = [{
    "userName": "Raju",
    "password": "Raju"
},
{
    "userName": "Vignesh",
    "password": "Vignesh"
},
{
    "userName": "Sathish",
    "password": "Sathish"
}]

def login():
    global users
    attempts = 1

    while attempts >0:
        if attempts == 4:
            print("Maximum attempt reached please try after sometime")
            break

        userN = input("Enter your userName: ")
        passN = input("Enter your password: ")

        isLoggedIn = False
        for user in users:
            if user["userName"] == userN and user["password"] == passN:
                isLoggedIn = True
                break

        if isLoggedIn:
            print("log in succesful")
            break
        else:
            print("Either userName or password incorrect.")
            attempts +=1

def registration():
    global users
    userName = input("Enter your userName: ")
    password = input("Enter your password: ")

    isExist = False

    for user in users:
        if user["userName"] == userName:
            print("Already user exist try to login")
            isExist = True
            break
    if isExist != True:
        users.append({
            "userName": userName,
            "password": password
        })
        print("Registered successfully. redirecting to login")
        login()

def resetPassword():
    global users
    userN = input("Enter your userName: ")
    passN = input("Enter your password: ")
    isUserExist = False

    for user in users:
        if user["userName"] == userN:
            user["password"] = passN
            print("Reset successfull...redirect to login")
            isUserExist = True
            login()
            break

    if isUserExist == False:
        print("user not present please register..")

         


# login()

option = input("Enter operation you want to perform 1.Login 2.Registration 3.Reset password")

if option == "1":
    login()
elif option == "2":
    registration()
elif option == "3":
    resetPassword()
else:
    print("Invalid operation")