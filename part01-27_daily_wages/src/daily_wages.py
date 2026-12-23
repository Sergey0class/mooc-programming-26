# Write your solution here

wage = float(input("Hourly wage:"))
worked = int(input("Hours worked:"))
week = input("Day of the week:")
wages = wage*worked 

if week == "Sunday":
   wages*=2 

print(f"Daily wages: {wages} euros")




