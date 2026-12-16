class Employee:
    def __init__(self,emp_id, emp_name, salary):
        self.emp_id=emp_id
        self.emp_name=emp_name
        self.salary=salary

class Address(Employee):
    def __init__(self, emp_id, emp_name, salary,state,city):
        super().__init__(emp_id, emp_name, salary)
        self.state= state
        self.city=city

class Developer(Address):
    def __init__(self, emp_id, emp_name, salary, state, city,skills):
        super().__init__(emp_id, emp_name, salary, state, city)
        self.skills = skills


dev = Developer(1, "Deva", 30000, "TN", "Chennai", "Python")
print(dev.__dict__)