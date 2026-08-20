x = 10 
print(type(x))

z = "Learning Python"
print(type(z))

value =  input("Enter a value: ")
print(type(value))

# type coversion and casting between data types

# type conversion/implicit
# happens automatically when we assign a value to a variable

# type casting/explicit
# happens when we manually convert one data type to another
# when we need to convert a value from one data type to another, 
# we can use built-in functions like int(), float(), str(), etc.

# practice:
age = 20 
height = 5.5
result = age + height
print("Result:", result)

user_input = input("Enter your no. of apples you have: ")
print("User input:", user_input)
apples = int(user_input)  # type casting from string to int
apples_needed = 10-apples
print("Apples needed:", apples_needed)