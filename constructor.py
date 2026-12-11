class UserData:
    # id=0
    # firstName=""
    # lastName=""
    # place=""

    def __init__(self, id, fname,lname,place):
        self.id=id
        self.firstName=fname
        self.lastName=lname
        self.place=place



user1=UserData(1,"Vignesh", "Kumar", "Chennai")
print(user1.__dict__)