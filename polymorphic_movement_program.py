class Animal:
    def __init__(self, name):
        self.name = name
    
    def move(self):
        raise NotImplementedError("Subclasses must implement move()")

class Bird(Animal):
    def move(self):
        return f"{self.name} is flying 🕊️"

class Fish(Animal):
    def move(self):
        return f"{self.name} is swimming 🐠"

class Dog(Animal):
    def move(self):
        return f"{self.name} is running 🐕"

class Vehicle:
    def __init__(self, model):
        self.model = model
    
    def move(self):
        raise NotImplementedError("Subclasses must implement move()")

class Car(Vehicle):
    def move(self):
        return f"{self.model} is driving 🚗"

class Airplane(Vehicle):
    def move(self):
        return f"{self.model} is flying ✈️"

class Boat(Vehicle):
    def move(self):
        return f"{self.model} is sailing ⛵"

# Create instances of animals
animals = [
    Bird("Robin"),
    Fish("Nemo"),
    Dog("Buddy")
]

# Create instances of vehicles
vehicles = [
    Car("Toyota"),
    Airplane("Boeing 747"),
    Boat("Sailboat")
]

# Demonstrate polymorphism
print("=== Animals Moving ===")
for animal in animals:
    print(animal.move())

print("\n=== Vehicles Moving ===")
for vehicle in vehicles:
    print(vehicle.move())

# Combined demonstration
print("\n=== Everything Moving Together ===")
all_movers = animals + vehicles
for mover in all_movers:
    print(move.move())
