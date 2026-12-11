class UserDetails:
    def __init__(self, id, username, state,city, techSkills):
        self.id = id
        self.username= username
        self.state = state
        self.city = city
        self.techSkills = techSkills


tech = ["Python", "Java", "JS"]
user = UserDetails(1, "Vignesh", "TN", "Chennai", tech)

print(user.__dict__)
print(user.techSkills[0])