# Defining with constants
PI = 3.14
# Using the constant to calculate the area of a circle
Radius = 5

Area = PI * (Radius ** 2)
print("Area of the circle is:", Area)

a = 5
b = 10 
c = 15
print("The value of a is:", a, "The value of b is:", b, "The value of c is:", c)

a , b , c = 5 , 10 , 15
print("The value of a is:", a, "The value of b is:", b, "The value of c is:", c)

# swaping values of a and b
a,b = b,a
print("After swapping the value of a is:", a, "The value of b is:", b)

# p,q = 1,2,3 
# wil show an error saying that not enough values to unpack (expected 2, got 3)
# and p,q,r = 1,2
# will show an error saying that not enough values to unpack (expected 3, got 2)

x = y = z = 10
print("The value of x is:", x, "The value of y is:", y, "The value of z is:", z)

x, y = 5+3, 10-5
print("The value of x is:", x, "The value of y is:", y)

# using print
username = "uzair"
print(username)

age = 14
print(username + " is " + str(age) + " years old.")

# using f-string
print(f"Hello {username}")
print(f"{username} is {age} years old" )

# another function is the format() function
print("hello, {}!".format(username))
print("{} is {} years old".format(username, age))

pi = 3.14159
print(f"the value of pi is :{pi :.1f}")

print('"hello world", he said\n')
print('\"hello world\", he said')
print("\n")
print("Username:\t",username,"\nAge:\t\t",age)


# personal profile creator
name = "Uzair"
age = 14
city = "Karachi"
age += 1

x,y,z = 10, 20,30
# print all variables iin a formatted way
print(f"Name: {name}\nAge: {age}\nCity: {city}\nX: {x}\nY: {y}\nZ: {z}")

# basic math operations
print(12-5)
print(4*7)
print(type(16/4))
print(17//6)
print(3*5)
print(4*6+8/4-9)

# Global and Local Variables
# Global values are defined outside of a function and can be accessed anywhere in the code, 
# also before a variable is defined, we write global in front of it to make it global,  
# while local values are defined inside a function and can only be accessed within that function.
# while for local values, we just make the variable where we need it like inside a function, and it will be local to that function.