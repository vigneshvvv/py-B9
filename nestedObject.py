class userData:
    def __init__(self, userName, mailID, address):
        self.userName = userName
        self.mailID = mailID
        self.address =address


class Address:
    def __init__(self, state, city):
        self.state = state
        self.city = city


add = Address("TN", "Chennai")
user = userData("Sathish", "sathish@gmail.com", add)
print(user.__dict__)

print(user.address.city)


