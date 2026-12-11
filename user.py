class UserData:
    id=0
    firstname=""
    lastname =""
    city=""



user1=UserData()
user1.id=1
user1.firstname="Vignesh"
user1.lastname="Kumar"
user1.city="Chennai"


user2=UserData()
user2.id=2
user2.firstname="Sathish"
user2.lastname="Kumar"
user2.city="Madurai"

print(user1.firstname)
print(user2.firstname)
print(user1.__dict__)


