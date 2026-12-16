class Employee:
    def __init__(self,emp_id,emp_name,salary):
        self.emp_id = emp_id
        self.emp_name=emp_name
        self.salary=salary

class Developer(Employee):
    def __init__(self, emp_id, emp_name, salary,skills):
        super().__init__(emp_id, emp_name, salary)
        self.skills = skills

class Manager(Employee):
    def __init__(self, emp_id, emp_name, salary,noOfEmployees):
        super().__init__(emp_id, emp_name, salary)
        self.noOfEmployees = noOfEmployees


dev = Developer(1, "Deva", 12000, "Python")

print(dev.__dict__)

manager = Manager(2, "Deva", 50000, 3)
print(manager.__dict__)