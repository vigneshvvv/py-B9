class User:
    id = 0
    firstname =""
    __lastname=""
    department=""

    def setLastName(self,lastname):
        self.__lastname = lastname

    def getLastName(self):
        return self.__lastname


user = User()
user.id = 1
user.__lastname = "Kumar"
user.setLastName("Yadhav")

print(user.__dict__)
print(user.getLastName())

