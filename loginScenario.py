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

        if isLoggedIn == True:
            print("log in succesful")
            break
        else:
            print("Either userName or password incorrect.")
            attempts +=1


login()