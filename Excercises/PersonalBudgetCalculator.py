# Personal Budget Calculator 

# Steo 1: Get income from the user
income = int(input('Enter yor total monthly income (in $): '))
# Steo 2: Get expernses from the user
groceries = int(input("Enter groceries expense (in $): "))
transport = int(input("Enter transport expense (in $): "))
utilities = int(input("Enter utilies expense (in $): "))
other_expenses = int(input("Enter other expenses expense (in $): "))

# Step 3: Calculate total expenses
total_expenses = groceries + transport + utilities + other_expenses

# Step 4: Calculate remaining budget
remaining_budget = income - total_expenses

# Step 5: Display Results
print("Total Income:", income,"$")
print("Total expenses:", total_expenses,"$")
print("Remaining budget:", remaining_budget,"$")
