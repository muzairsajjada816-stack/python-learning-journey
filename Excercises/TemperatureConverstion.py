# Temperature Concersion Program

# step 1: Input Temperature in Celsius
celsius = float(input("Enter temperature in Celsius: "))

# step 2: Convert Celsius to Fahrenheit
fahrenheit = (celsius * 9/5) + 32
print(f"Temperature in Fahrenheit: {fahrenheit}°F")

# step 3: Convert Fahrenheit to Celsius
celsius = (fahrenheit - 32) * 5/9
print(f"Temperature in Celsius: {celsius}°C")
