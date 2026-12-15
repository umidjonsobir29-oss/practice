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


print("==== Keyword & default arguments ====")

# Define


def give_greet(name, age):
    print("give_greet is executed")
    return f"HI {name}, you are {age} years old!"


def cycle_to(destination, period="4.5 months"):
    print("I started my journey")
    return f"i will be cycling to {destination} and it will take around {period}"


# Call
result7 = give_greet(name="Andy", age=25)
print("result7:", result7)

result8 = cycle_to(destination="Dublin", period="5 months")
print("result8:", result8)

result9 = cycle_to(destination="London")
print("result9:", result9)


print("==== Scope ====")

b = 23  # 3
# Define


def calculate(a, b):  # 2
    c = a+b  # 1
    print(f"c value: {c}")


# Call
calculate(13, 37)
