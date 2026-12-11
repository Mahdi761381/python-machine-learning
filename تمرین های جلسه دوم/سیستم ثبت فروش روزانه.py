import os
os.system("cls")
total=0
high=0
low=0
number_sale=int(input("enter number sale for today:"))
for i in range(number_sale):
    price=int(input("enter amount sale:"))
    total+=price
    if price>500000:
        high+=1
    else:
        low+=1
if number_sale>0:
    avg=total/number_sale
else:
    avg=0
print("total of sale",total)
print("high of 500000:",high)
print("low of 500000:",low)
print("avg of sale",avg)