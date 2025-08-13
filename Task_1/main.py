# Define a class 

class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color
# Constructor to initialize the attributes
    def display(self):
        print(f"Brand: {self.brand}, Color: {self.color}")

# to represent a car with attributes brand and color
car1 = Car("Toyota", "Red")
car2 = Car("Honda", "Blue")
# display the attributes of the car objects
car1.display()
car2.display()

# Example of Student
class Student:
    def __init__(self, name, age,grade):
        self.name = name
        self.age = age
        self.grade = grade
    
    def get_details(self):
        return f"Name: {self.name}, Age: {self.age}, Grade: {self.grade}"
    
# Create instances of the Student class
student1 = Student("Saba", 20, "A")
student2 = Student("Ali", 22, "B")

# Display the details of the students
print(student1.get_details())
print(student2.get_details())

    