class Animal:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method.")

class Dog(Animal):
    def move(self):
        print("Running ")

class Fish(Animal):
    def move(self):
        print("Swimming ")

class Bird(Animal):
    def move(self):
        print("Flying ")

class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method.")
    
   

class Car(Vehicle):
    def move(self):
        print("Driving ")

    

class Plane(Vehicle):
    def move(self):
        print("Flying ")

class Boat(Vehicle):
    def move(self):
        print("Sailing ")

        # List of objects from different classes
objects = [Dog(), Fish(), Bird(), Car(), Plane(), Boat()]

# All of them respond to move()
for obj in objects:
    obj.move()
        
