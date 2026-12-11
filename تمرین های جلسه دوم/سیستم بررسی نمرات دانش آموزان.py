import os
os.system("cls")
total=0
passed=0
failed=0
number=int(input("enter students number of class:"))
for i in range(1,number+1):
    score=float(input("enter a score:"))
    if score>=0 and score<=20:
        total+=score
        if score>=10:
            passed+=1
            print("pass")
        else:
            failed+=1
            print("fail")
    else:
        print("erorr")
avg=total/number             
print("number of passed:",passed)
print("number of failed:",failed)
print("avg:",avg)                