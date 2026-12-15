""" FUNCTIONS
(1) DEFINE vs CALL
Parametr vs Argument
Keyword & default arguments
Scope
"""

print("==== DEFINE(parametr) VS CALL(argument) ====")
# build function > print() type()
# Function - reusable block of code!
# Instead of block {} in JAVA, Python uses indentation!

# Define(parametr) - build


def greet(a):
    print(f"How are you doing, {a}")


def travelling(s):
    print(f"Travelling around {s}")


def cycling(d):
    print(f"Cycling from Bukhara to  {d}")


def greeting(b):
    print("greeting is executed")
    return f"HI! {b}"


def travel(f):
    print("I have started my travel")
    return f"GOOD {f}"


def cycle(g):
    print("it will take about 5 months to get there")
    return f"I need tons of {g}"


# Call(argument) - execute
result1 = greet("Andy")
print("result1:", result1)

result2 = travelling("World")
print("result2:", result2)

result3 = cycling("Dublin")
print("result3", result3)

result4 = greeting("Justin")
print("result4:", result4)

result5 = travel("LUCK")
print("result5:", result5)

result6 = cycle("money")
print("result6:", result6)
