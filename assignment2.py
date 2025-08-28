# polymorphism

class Animal:
    def move(self):
        print("This animal moves in a generic way.")

class Car(Animal):
    def move(self):
        print("Driving 🚗")

class Plane(Animal):
    def move(self):
        print("Flying ✈️")

print("--- Activity: Polymorphism (simple) ---")
things = [Car(), Plane()]

for t in things:
    t.move()