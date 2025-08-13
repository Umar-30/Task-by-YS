class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species 

    def make_sound(self):
        return "some generic sound"

# class Dog inherits from Animal
class Dog(Animal):
    def __init__(self, name):
        super().__init__(name, "dog")

    def make_sound(self):
        return "bark"

# class Cat inherits from Animal
class Cat(Animal):
    def __init__(self, name):
        super().__init__(name, "cat")

    def make_sound(self):
        return "meow"

# class Lion inherits from Animal
class Lion(Animal):
    def __init__(self, name):
        super().__init__(name, "Lion")

    def make_sound(self):
        return "roar"

# Training class for multiple inheritance
class Training:
    def trained_behavior(self):
        return f"{self.name} performs a trick!"

# TrainedDog using multiple inheritance
class TrainedDog(Dog, Training):  
    def __init__(self, name):
        super().__init__(name)

# Polymorphism in action
def show_sound(animal):
    print(f"{animal.name} the {animal.species} says: {animal.make_sound()}")

# Creating instances
dog = Dog("Buddy")
cat = Cat("Kitty")
lion = Lion("Simba")
train_dog = TrainedDog("Floppy")

# Demonstrating polymorphism
for animal in [dog, cat, lion, train_dog]:
    show_sound(animal)

# Demonstrating multiple inheritance
print(train_dog.trained_behavior())
