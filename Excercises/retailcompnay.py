# You are working for a retail company. 
# Your manager asks you to create a Python program that stores a product name, 
# its base price, and a tax rate using variables. 
# The program should calculate the final price after tax and display the details in a clear format.
product_name = 'Anime Figure'
base_price = 99.99
tax_rate = 0.07
tax = base_price * tax_rate
final_price = base_price + tax
print(f"Product Name: {product_name}")
print(f"Base Price: ${base_price:.2f}")
print(f"Tax Rate: {tax_rate * 100:.0f}%")
print(f"Tax Amount: ${tax:.2f}")
print(f"Final Price after Tax: ${final_price:.2f}")