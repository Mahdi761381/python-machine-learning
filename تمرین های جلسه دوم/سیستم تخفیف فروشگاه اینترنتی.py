import os
os.system("cls")
price=int(input("enter your price:"))
if price<=1000000:
    final_price=price
    print("discount amount=0%")
elif 1000000<=price<=3000000:
    final_price=price*0.9
    print("discount amount=10%")
elif price>=3000000:
    final_price=price*0.8
    print("discount amount=20%")
print(final_price)            
