"""OBJECTS
(1) What is an OBJECT?
(2)Iterable objects & Range
(3)DICTIONARY
(4)Error handling system
"""

import array  # package/module
import math  # package
from math import ceil
print("==== What is an OBJECT? ====")
# An object has method and state properties.
# Everything is object in python!

print(type("Hello World!"))
print(type(99))
print(type(True))
print(type(array))
print(type(math))

# paradigm > Functional programming & OOP
# OOP 4 concepts  > Abstraction & Encapsulation & Inheritance & Polimorphism

result1 = math.ceil(56.6)
print("result1:", result1)

result2 = ceil(34.4)
print("result2:", result2)
