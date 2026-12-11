import os
os.system("cls")
hours=float(input("enter hours of work:"))
wage=float(input("enter wage of a hours:"))
if hours<=40:
    salary_normal=wage
    ezafekari=0
elif hours>=40:
    salary_normal=hours*wage
    overtime=(hours-40)*wage*1.5
salary_finaly=salary_normal+overtime
print("--------------------")
print("hours:",hours)
print("hoghogh_adi:",salary_normal)
print("ezafekari:",overtime)
print("hoghogh_nahayei:",salary_finaly)