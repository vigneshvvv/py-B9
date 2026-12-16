class Employee:
    def __init__(self,emp_id, emp_name, salary):
        self.emp_id=emp_id
        self.emp_name=emp_name
        self.salary=salary

class Address:
    def __init__(self,state,city):
        self.state=state
        self.city=city

class Developer(Employee, Address):
    def __init__(self, emp_id, emp_name, salary,state,city,skills):
        Employee.__init__(self,emp_id, emp_name, salary)
        Address.__init__(self,state,city)
        self.skills = skills


dev = Developer(1, "Deva", 30000, "TN", "Chennai", "Python")
print(dev.__dict__)