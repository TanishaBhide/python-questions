class Employee:
    def __init__(self,role,dept,salary):
        self.role=role
        self.dept=dept
        self.salary=salary
    def details(self):
        print("Role:",self.role)
        print("Department:",self.dept)
        print("Salary:Rs.",self.salary)
        print("Name is:",self.name)
        print("Age is:",self.age)
class Engineer(Employee):
    def __init__(self,name,age):
        self.name=name
        self.age=age
        super().__init__("Engineer","IT","200000")
        super().details()

e1=Engineer("Rahul",40)
e1.details()