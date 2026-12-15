class Animal:
    def __init__(self, name):
        self.name = name

    def make_sound(self):
        print(self.name, "makes a sound.")

    def eat(self):
        print(self.name, "is eating.")

class Lion(Animal):
    def make_sound(self):
        print(self.name, "roars loudly!")

    def eat(self):
        print(self.name, "eats fresh meat.")

class Elephant(Animal):
    def make_sound(self):
        print(self.name, "trumpets!")

    def eat(self):
        print(self.name, "eats grass and fruits.")

class Cow(Animal):
    def make_sound(self):
        print(self.name, "moo!")

    def eat(self):
        print(self.name, "eats grass.")

lion = Lion("Simba")
elephant = Elephant("Dumbo")
cow = Cow("Bessie")

lion.make_sound()
lion.eat()
print("-----")

elephant.make_sound() 
elephant.eat()   
print("-----")

cow.make_sound()  
cow.eat()   
print("-----")