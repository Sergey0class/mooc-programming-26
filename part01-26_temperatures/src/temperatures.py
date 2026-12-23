# Write your solution here

temperatureF = float(input("Please type in a temperature (F):"))
temperatureC = (temperatureF-32)/1.8

print(f"{temperatureF} degrees Fahrenheit equals {temperatureC} degrees Celsius")

if temperatureC < 0:
    print("Brr! It's cold in here!")

