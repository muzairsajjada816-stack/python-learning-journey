item_1 = "Milk"
item_2 = "Bread"
item_3 = "Eggs"

price_1 = 16.50
price_2 = 13.75
price_3 = 10.00
delivery_charges = 30.00

Total = price_1 + price_2 + price_3 
Total_Bill = int(Total)
print("The total bill: ",Total_Bill)
Updated_Total_Bill = price_1 + price_2 + price_3 + delivery_charges
print("The items were:\n", 
item_1,",",
item_2,",",
item_3)
print("The final updated bill with delivery charges is: ", Updated_Total_Bill)

