# Write your solution here

# Write your solution here

countCafeteria = int(input("How many times a week do you eat at the student cafeteria?"))
priceCafeteria = float(input("The price of a typical student lunch?"))
priceWeekgroceries = float(input("How much money do you spend on groceries in a week?"))

print("Average food expenditure:")

print(f"Daily: {(priceCafeteria*countCafeteria+priceWeekgroceries)/7} euros")
print(f"Weekly: {(priceCafeteria*countCafeteria+priceWeekgroceries)} euros")