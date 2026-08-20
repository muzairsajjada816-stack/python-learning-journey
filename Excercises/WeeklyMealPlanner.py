# contants
Water_Litres_Per_Day = 2

# predefined values of  meals
breakfast = "Cereal and milk"
lunch = "Chicken salad"
dinner_monday = "Grilled chicken"
dinner_tuesday = "Pasta"
dinner_wednesday = "Tacos"
dinner_thursday = "Pizza"
dinner_friday = "Fish and chips"
dinner_saturday = "Burgers"
dinner_sunday = "Roast Dinner"

# Display the meal plan
print("\nWeekly Meal Planner")
print("Day        |  Breakfast  |  Lunch          |  Dinner")
print("-"*20)
print("Monday    | " + breakfast + " | " + lunch + " | " + dinner_monday)
print("Tuesday   | " + breakfast + " | " + lunch + " | " + dinner_tuesday)
print("Wednesday | " + breakfast + " | " + lunch + " | " + dinner_wednesday)
print("Thursday  | " + breakfast + " | " + lunch + " | " + dinner_thursday)
print("Friday    | " + breakfast + " | " + lunch + " | " + dinner_friday)
print("Saturday  | " + breakfast + " | " + lunch + " | " + dinner_saturday)
print("Sunday    | " + breakfast + " | " + lunch + " | " + dinner_sunday)

# Calculate and display the total meals and water requirements
total_meals = 3 * 7  
weekly_water = Water_Litres_Per_Day * 7
print("\nTotal meals planned:", str(total_meals))
print("Total water required for the week:", weekly_water, "litres")