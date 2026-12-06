# Python operators

"""operators are used to perform oprations on a variables and value,
In the example below, we use the (+) operotors to add together two values"""

# Example :-
print(10 + 20)

"""types of operators"""
# 1) Arithmetic operators
# 2) Assignment operators
# 3) comparison operators
# 4) Logical operators
# 5) Identity operators
# 6) Membership operators
# 7) Bitwise perators


"""Python Arithmetic operators"""

x = 15
y = 4

print(x + y)     # Addition 
print(x - y)     # Subtraction
print(x * y)     # Multiplication
print(x / y)     # Division
print(x % y)     # Modulus
print(x ** y)    # Exponentiation
print(x // y)    # Floor division

"""Mini project in calculator"""

num1 = int(input("Enter first number :-"))
num2 = int(input("Enter second number :-"))
ans = num1 + num2
print("Addition :-", ans)

num1 = int(input("Enter first number :-"))
num2 = int(input("Enter second number :-"))
ans = num1 - num2
print("Subtraction :-", ans)

num1 = int(input("Enter first number :-"))
num2 = int(input("Enter second number :-"))
ans = num1 * num2
print("Multiplication :-", ans)

num1 = int(input("Enter first number :-"))
num2 = int(input("Enter second number :-"))
ans = num1 / num2
print("Division :-", ans)




"""Assignment operators"""

x = 5	   	
x += 3	   	
x -= 3    		
x *= 3	
x /= 3	
x %= 3	
x //= 3	
x **= 3	
x &= 3
x |= 3	
x ^= 3		
x >>= 3		
x <<= 3	




""" Comparison operators """

#  ==   (Equal)
#  !=   (Not Equal)
#  >    (Grater Than)
#  <    (Less than)
#  >=   (Greater than or equal to)
#  <=   (Less than or equal to)

# Example :-
a = 10
b = 10
print(a == b)

a = 10
b = 20
print(a != b)

a = 10
b = 5
print(a > b)

a = 2
b = 4
print(a < b)

a = 20
b = 20
print(a >= b)

a = 10 
b = 10
print(a <= b)



"""Logical operators"""
# 1) and
x = 5
print(x > 3 and x < 10) # True and True 
# and का नियम है: दोनों conditions True होनी चाहिए, तभी final result True आएगा।

# 2) or
x = 5
print(x > 3 or x < 4)  # True or False
# or का नियम है: अगर दोनों conditions में से कोई एक भी True है, तो पूरा result True होगा।

# 3) not
x = 5
print(not(x > 3 and x < 10)) # True and True but not is chenge the vslue not हमेशा result को उल्टा कर देता है। - True → False - False → True


"""Identify operators"""

# 1) is 
# 2) is not

x = ["apple", "banana"]
y = ["apple", "banana"]
z = x
print(x is z)
# returns True because z is the same object as x
print(x is y)
# returns False because x is not the same object as y, even if they have the same content
print(x == y)
# to demonstrate the difference betweeen "is" and "==": this comparison returns True because x is equal to y



x = ["apple", "banana"]
y = ["apple", "banana"]

print(x is not y)  # is not difrent object in list ans is (True)


"""Membership operators"""

x in y
x not in y
# Example :-


fruits = ["Apple", "Banana", "cherry"]
print("Apple" in fruits)

fruits = ["Apple", "Banana", "cherry"]
print("Mango" not in fruits)


"""Bitwise Operators"""

# (&)  AND
# (|)  OR
# (^)  XOR
# (~)  NOT
# (<<) Zero fill left shift
# (>>) Signed right shift

# Example :-
print(6 & 3)
print(6 | 3)
print(6 ^ 3)
print(~3)
print(3 << 2)
print(8 >> 2)


# AND &
name = input("Enter user name :")
pas = input("Enter pass :")

if (name == "Jay") and (pas == "1234"):
    print("welcome")
else:
    print("DDD")




