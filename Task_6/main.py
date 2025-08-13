# step 1: Composition inside the Employee class

class Department:
    def __init__(self, name):
        self.name = name

class Employee:
    Employee_count = 0  # class variable to keep track of the number of employees

    def __init__(self, name, age, department_name):
        self.name = name
        self.age = age
        self.department = Department(department_name)
        Employee.Employee_count += 1

    @staticmethod
    def company_slogan():  # static method 
        print("Delivering Excellence Together")

# step 2: Aggregation - project contains existing Employee objects
class Project:
    def __init__(self, project_name, employees):
        self.project_name = project_name
        self.employees = employees  

    def show_employees(self):
        print(f"Employees working on project {self.project_name}:")
        for employee in self.employees:
            print(f" - {employee.name} ({employee.department.name})")

# step 3: MRO & super()
class A:
    def __init__(self):
        print("A constructor")

    def show(self):
        print("A show")

class B(A):
    def __init__(self):
        super().__init__()
        print("B constructor")

    def show(self):
        super().show()
        print("B show")

class C(A):
    def __init__(self):
        super().__init__()
        print("C constructor")

    def show(self):
        super().show()
        print("C show")

class D(B, C):
    def __init__(self):
        super().__init__()
        print("D constructor")

    def show(self):
        super().show()
        print("D show")

# ----Testing the system ----

# Composition Demo
emp1 = Employee("Ali", 30, "HR")   
emp2 = Employee("Sara", 28, "IT")   

# Static method and class variable usage
Employee.company_slogan()
print(f"Total Employees: {Employee.Employee_count}\n")

# Aggregation Demo
project1 = Project("Alpha", [emp1, emp2])
project1.show_employees()

# MRO & super() Demo
d = D()
d.show()

# Show MRO of class D
print("\nMethod Resolution Order for class D:")
for cls in D.__mro__:
    print(cls)
