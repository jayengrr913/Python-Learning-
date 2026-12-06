# Python casting

x = 1
print(type(x))

# data type casting to another data type

x = "1"
x = int(x)
print(type(x), x)

x = 1
x = str(x)
print(type(x), x)

x = 1
x = float(x)
print(type(x), x)


""" Python String formatying"""

# Example :-
txt = f"The price is 49 dollars"
print(txt)

name = "Jay"
age = 19
print(f"My name is {name}, and my age is {age} ")

price = 59
txt = f"The price is {price:.2f} dollars"
print(txt)


txt = f"The price is {20 * 59} dollars"
print(txt)


