# Write your solution here

gift_money = float(input("Value of gift:"))

tax17 = 142100 + (gift_money - 1000000) * 0.17
tax15 = 22100 + (gift_money - 200000 ) * 0.15
tax12 = 4700 + (gift_money - 55000) * 0.12
tax10 = 1700 + (gift_money - 25000) * 0.10
tax8 = 100 + (gift_money - 5000) * 0.08

if gift_money >= 1000000:
    print(f"Amount of tax: {tax17}")
elif gift_money >= 200000:
    print(f"Amount of tax: {tax15}")
elif gift_money >= 55000:
    print(f"Amount of tax: {tax12}")
elif gift_money >=  25000:
    print(f"Amount of tax: {tax10}") 
elif gift_money >=  5000:
    print(f"Amount of tax: {tax8}")
else:
    print("No tax!")    

     