import os
os.system("cls")
password="9876"
for i in range(3):
    user_password=input("enter password:")
    if user_password==password:
        print("succesful login")
        break
    else:
        remaining_opportunity=3-(i+1)
        print("password is false")
    if remaining_opportunity==0:
        print("your acount has been blocked due to an unsucessful login")