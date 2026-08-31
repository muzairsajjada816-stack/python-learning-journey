'''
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

# Introduction to strings 
# string are used to store or manipulate text
# single qoutes:
print('hello') 
# double qoutes:
print("hello")
# triple qoutes:
print("""hello""")
# can not change individual characters directly in string
# u can use + to combine two text together like and called concentanation
print("hello" + " World") 
# we can use * operator to multiple the string
print("hi" * 2)
# we have many functions for strings like
print("PyTYhon".lower()) 
print("PyTyhon".upper()) 
# .strip remove extra spaces 
print("  hello  ".strip()) 
# for condition on string there are some functions also i will tell u two 
print("python".startswith('py'))
print("python".endswith("on"))
'''
# string slicing techniques
text = "I am Uzair"
print(text[0:10])
print(text[5:8])
print(text[-10:])
print(text[0:12:2])
print(text[::-1])

# using escape characters in strings
# \n
# \t
# \\
# 
# 


import re 
text = "Contact me at 123-456-7890 for more details"
pattern = r"\d{3}-\d{3}-\d{4}"
print(re.search(pattern, text).group())
