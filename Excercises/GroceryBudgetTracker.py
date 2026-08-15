# Grocery Budget Tracker


budget = 100.00
item1_price = 15.00
item2_price = 10.00
item3_price = 20.00
tax_rate = 0.05  # 8% tax
subtotal = item1_price + item2_price + item3_price
tax = subtotal * tax_rate
remaining_budget = budget - subtotal - tax
print(f"Grocery tax (5%) applied on total: ${tax:.2f}")
print(f"Remaining budget after purchases and tax: ${remaining_budget:.2f}")