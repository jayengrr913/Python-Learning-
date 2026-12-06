""" List are used to multiple items in a single variable.
List are created using square brackets, List items are ordered, changeable, and allow duplicate values.
List items are indexed, the first item has index [0], the second item has index [1] etc."""
# Example :

this_list = ["Apple", "Banana", "Mango"]
print(this_list) 

data = ["Jay", 19, 76.80, True]
print(data)

name, age, marks, student = data
print(name)
print(age)
print(marks)
print(student)

""" List Slicing Access List Items"""

# Positive indexing

numbers = [10, 20, 30, 40, 50]
print(numbers[0])
print(numbers[1])
print(numbers[2])
print(numbers[3])
print(numbers[4])

# Negitive indexing

numbers = [10, 20, 30, 40, 50]
print(numbers[-1])
print(numbers[-2])
print(numbers[-3])
print(numbers[-4])
print(numbers[-5])

# String slicing access list iteam

numbers = [10, 20, 30, 40, 50]
print(numbers[1:4])
print(numbers[:2])
print(numbers[2:])
print(numbers[::2])
print(numbers[::-1]) # Revarce list


""" Change list iteams """

fruits = ["Apple", "Banana", "Mango"]
fruits[1] = "Oreng"


fruits = ["Apple", "Banana", "Mango"]
fruits[1:3] = "Oreng", "Kiwi"
print(fruits)





""" List method in python """


# 1) append() Add one element at the end of list
fruits = ["Apple", "Banana", "Cerry"]
fruits.append("Mango")
print(fruits)


# 2) extend() adds multiple elements from onother list is iterable
fruits = ["Apple", "Banana", "Cerry"]
fruits.extend([10, 20])
print(fruits)

# 3) insert() Add an element at a specified in index 
fruits = ["Apple", "Banana", "Cerry"]
fruits.insert(1, "Mango")
print(fruits)

# 4) remove() Remove the value for list
fruits = ["Apple", "Banana", "Cerry"]
fruits.remove("Banana")
print(fruits)

# 5) pop() Remove and returns an element default is lat
fruits = ["Apple", "Banana", "Cerry"]
x = fruits.pop(1)
print(x)
print(fruits)

# 6) clear() Remove all element
fruits = ["Apple", "Banana", "Cerry"]
fruits.clear()
print(fruits)

# 7) index() Returns the index of the first mathing elements
fruits = ["Apple", "Banana", "Cerry"]
print(fruits.index("Banana"))

# 8) count() counts how many times an element appears
number = [10, 20, 30, 20, 40, 50, 30, 20]
print(number.count(20))


# 9) sort() The sort() method sorts the list ascending by default.
number = [4, 3, 5, 1, 2]
number.sort()
print(number)

# 10) reverse() method reverses the sorting order of the elements. 
number = [1, 2, 3, 4, 5]
number.reverse()
print(number)

# 11) sort() and reverse()
number = [20, 40, 10, 60, 30, 50]
number.sort(reverse=number)
print(number)

# 12) copy() Create a shallow copy of a list
fruits = ["Apple", "Banana", "Cerry"]
x = fruits.copy()
print("x :-", x)  # copy list 
print(fruits)


"""List functin used"""
len()
max()
min()
list()

# 1) len()
number = [10, 20, 30, 40, 50]
x = len(number)
print("len:-", x)


# 2) max()
number = [10, 45, 67, 39, 29]
x = max(number)
print("Maximam :-", x)  #list is bigest numbers is show

# 3) min()
number = [20, 10, 59, 39, 9, 12]
x = min(number)
print("Minmum :-", x)

# list()
information = ("Jay", 19, 76.80, True)
convert_list = list(information)
print("Tuple change to list :-", convert_list)


colors = "red", "green", "pink", "Black"
colors_list = list(colors)
print(colors_list)