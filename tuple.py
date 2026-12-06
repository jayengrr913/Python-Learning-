"""In python, a tuple is an ordered, immutable collection of items used t store multiple value in single variable 
Once a tuple is created, you cannot, add, remove, or change its elements
Tuple are written with round brackets () and comma-separated values"""
# Example :-

tuple_demo = ("Jay", 19, True, 76.80)
print(tuple_demo)


""" Immplicit Tuple"""

# Example :-
fruits = "apple", "banana", "oreng", "kiwi"
print(fruits)

details = "jay", 19, True, 76.80
print(details)


"""Nested tuple """

nested_tuple = ((10, 20), (30, 40), (50, 60))
print(nested_tuple)

# indexing :-
print(nested_tuple[0][0])
print(nested_tuple[1][0])


""" Indexing and slicing"""

print(fruits[0])    # Output: 'apple'
print(fruits[-1])   # Output: 'date'
print(fruits[1:3])  # Output: ('banana', 'cherry')


"""Tuple method"""
# The tuple.count(value) method returns the total number of times a specified value appears in a tuple
# count() 
fruits = ("apple", "banana", "mango", "apple")
print(fruits.count("apple"))

# count()
number = (10, 20, 20, 10, 20, 30, 40 ,20, 50)
print(number.count(20))


# index()
fruits = ("apple", "banana", "apple", "orange", "apple")
print(fruits.index("banana"))

# index()
number = (1, 2, 3, 4, 5, 6)
num = number.index(2)
print(num)

# index()
fruits = ("apple", "banana", "apple", "orange", "apple")
num = fruits.index("apple", 3)
print(num)

# index()
number = (23, 34, 51, 40, 21)
x = number.index(51)
print(x)

"""Python built-in function"""
number = (10, 20, 30, 40, 50)
print(max(number))  # max() is tuple in bigest value of in print

print(min(number))  # min() is tuple in smolest value of in print

print(len(number))  # len() tuple lenght show the output


number = [1, 2, 3, 4, 5]  # convert to the list are chenge in tuple we can use for tuple() built in function
t = tuple(number)
print(t)

color = {"red", "pink"} # set data type change to tuple data type
t = tuple(color)
print(t)


range1 = range(1, 11)
main = tuple(range1)
print(main)
