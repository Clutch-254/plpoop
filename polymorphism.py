class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
    
    def move(self):
        print(f"{self.name} is moving")
    
    def make_sound(self):
        print(f"{self.name} makes a sound")


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Dog")
        self.breed = breed
    
    def move(self):
        print(f"{self.name} the {self.breed} is running on four legs 🐕")
    
    def make_sound(self):
        print(f"{self.name} barks: Woof woof!")


class Bird(Animal):
    def __init__(self, name, species):
        super().__init__(name, species)
    
    def move(self):
        print(f"{self.name} the {self.species} is flying through the sky 🦅")
    
    def make_sound(self):
        print(f"{self.name} chirps: Tweet tweet!")


class Fish(Animal):
    def __init__(self, name, species):
        super().__init__(name, species)
    
    def move(self):
        print(f"{self.name} the {self.species} is swimming underwater 🐟")
    
    def make_sound(self):
        print(f"{self.name} makes bubbles: Blub blub!")


class Snake(Animal):
    def __init__(self, name, species):
        super().__init__(name, species)
    
    def move(self):
        print(f"{self.name} the {self.species} is slithering on the ground 🐍")
    
    def make_sound(self):
        print(f"{self.name} hisses: Ssssss!")


class Kangaroo(Animal):
    def __init__(self, name):
        super().__init__(name, "Kangaroo")
    
    def move(self):
        print(f"{self.name} the Kangaroo is hopping and jumping 🦘")
    
    def make_sound(self):
        print(f"{self.name} makes a clicking sound!")


dog = Dog("Buddy", "Golden Retriever")
bird = Bird("Tweety", "Canary")
fish = Fish("Nemo", "Clownfish")
snake = Snake("Slither", "Python")
kangaroo = Kangaroo("Joey")

animals = [dog, bird, fish, snake, kangaroo]

print("=== Animals Moving ===")
for animal in animals:
    animal.move()
    print()

print("\n=== Animals Making Sounds ===")
for animal in animals:
    animal.make_sound()
    print()