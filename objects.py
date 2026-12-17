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


print("==== Error handling system ====")
car_dict = dict(name="Tayota", year=2026, electric=True)
result = car_dict["name"]
print("result:", result)

"""
try:
    print("passed here ")
    resulto = car_dict["origin"]
    print("resulto:", resulto)
except KeyError as err:
    print("No origin state property found:", err)
else:
    print("Executed succesfully without errors")
finally:
    print("Finally closing logic")

try:
    print("passed here ")
    a = car_dict.speed
    resulto = car_dict["origin"]
    print("resulto:", resulto)
except KeyError as err:
    print("No origin state property found:", err)
except AttributeError as err:
    print("No speed found:", err)
else:
    print("Executed succesfully without errors")
finally:
    print("Finally closing logic")


try:
    print("passed here ")
    a = car_dict.speed
    resulto = car_dict["origin"]
    print("resulto:", resulto)
except (KeyError,AttributeError)  as err:
    print("ERROR:", err)
else:
    print("Executed succesfully without errors")
finally:
    print("Finally closing logic")
"""
try:
    print("passed here ")
    a = car_dict.speed
    resulto = car_dict["origin"]
    print("resulto:", resulto)
except Exception as err:
    print(" General ERROR:", err)
else:
    print("Executed succesfully without errors")
finally:
    print("Finally closing logic")
