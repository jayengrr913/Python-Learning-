# first python code 
# print("Hello, Jay")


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