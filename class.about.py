"""Class
(1) What is class
(2) ordinary vs static properties
(3) special methods
"""

print("==== What is class ====")
# class - blueprint for object creation!
# structure > state constructor method


class Person():
    # state
    message = "static state property"

    # constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # methods
    def introduce(self):
        print(f"{self.name} says: How are you doing!")

    def say_age(self):
        print(f"{self.name} says i am {self.age} years old!")

    @classmethod
    def explain(cls):
        print("static method property executed")


person1 = Person("Andy", 25)
person2 = Person("Chris", 28)
person3 = Person("Holmes", 35)

# ordinary state property
print("person1.name:", person1.name)

# ordinary method
person1.introduce()
person2.say_age()

print("==== ordinary vs static properties ====")
# static state
new_message = Person.message
print("new_message:", new_message)

# static method
Person.explain()
