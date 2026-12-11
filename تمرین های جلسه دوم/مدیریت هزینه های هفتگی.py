import os
os.system("cls")
sum=0
max=0
for i in range(1,8):
    cost=float(input("enter cost of every day:"))
    sum=sum+cost
    if cost>max:
        max=cost
avg=sum/7
print("sum:",sum)
print("avg:",avg)
print("max:",max)