class Dog:
    def sound(self):
        print("Dog barks")

class Cat:
    def sound(self):
        print("Cat meows")

class Duck:
    def sound(self):
        print("Duck quacks")


def make_sound(animal):
    animal.sound()


dog = Dog()
cat = Cat()
duck = Duck()

make_sound(dog)
make_sound(cat)
make_sound(duck)