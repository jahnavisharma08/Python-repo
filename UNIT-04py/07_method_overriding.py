# class Animal:
#     def sound(self):
#         print("I am Animal")
# class Dog(Animal):
#     def sound(self):
#        print("barks")
# # animal_01=Animal()
# # animal_01.sound()
# dog_01=Dog()
# dog_01.sound()

class Dog:
    def speak(self):
        return "Woof"

class Cat:
    def speak(self):
        print("meow")

class Cow:
    def speak(self):
        return "Moo"

d=Dog()
print(d.speak())
c=Cat()
c.speak()