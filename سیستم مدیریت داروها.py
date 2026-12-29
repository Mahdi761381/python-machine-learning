import os 
os.system("cls")
medicines=[
    {"title":"estaminofon","price":50000,"count":50},
    {"title":"Ibuprofen","price":30000,"count":20},
    {"title":"Amoxisilin","price":40000,"count":0}
]
while True:
    print("1.show medicines")
    print("2.add medicine")
    print("3.delete medicine")
    print("4.search medicine")
    print("5.update price")
    print("6.increase count of medicine")
    print("7.buy medicine")
    print("8.show medicines of count=0")
    print("9.show expensive medicine")
    print("10.balance of pharmacy")
    print("11.show all medicine")
    print("12.exit")
    choice=int(input("enter option:"))
    if choice==1:
        print(medicines)
    elif choice==2:
        name_medicine=input("enter name medicine for add:")
        price_medicine=int(input("enter price medicine for add:"))
        count_medicine=int(input("enter count medicine for add:"))
        medicines.append({"title":name_medicine,"price":price_medicine,"count":count_medicine})    
        if name_medicine in medicines:
            print("already in list")
        else:
            print("added")
    elif choice==3:
        name=input("enter name medicine for delete:")
        for i in range(len(medicines)):
            if medicines[i]["title"]==name:
                print(medicines[i])
                medicines.pop(i)
                print("deleted")
                break
    elif choice==4:
        name_medicine=input("enter name medicine for search:")
        for i in medicines:
            if i["title"]==name_medicine:
                print(i)
                break
        else:
                print("not found this medicine")
    elif choice==5:
        name=input("enter name medicine:")
        for medicine in medicines:
            if medicine["title"]==name:
                new_price=int(input("enter new price:"))
                medicine["price"]=new_price
                print("updated")
                break
        else:
            print("not found")
    elif choice==6:
        name=(input("enter name of medicine:"))
        for medicine in medicines:
            if medicine["title"]==name:
                new_count=int(input("enter new count:"))
                medicine["count"]=new_count
                print("updated")
                break
        else:
            print("not found")
    elif choice==7:
        name=input("enter name medicine:")
        for medicine in medicines:
            if medicine["title"]==name:
                count=int(input("how many to sell?:"))
                if count<=0:
                    print("invalid number")
                elif count>medicine["count"]:
                    print("not enough")
                else:
                    medicine["count"]-=count
                    total=count*medicine["price"]
                    print("total price",total)
                    print("remaining:",medicine["count"])
                    break
        else:
            print("not found")       
    elif choice==8:
        for medicine in medicines:
            if medicine["count"]==0:
                print(medicine)
        else:
            print("error")
    elif choice==9:
        if len(medicines)==0:
            print("no medicine")
        else:
            expensive=medicines[0]
            for medicine in medicines:
                if medicine["price"]>expensive["price"]:
                    expensive=medicine
            print("most expensive:",expensive["title"])
            print("price",expensive["price"])  
    elif choice==10:
        total=0
        for medicine in medicines:
            value=medicine["price"]*medicine["count"]
            print(medicine["title"],";",value)
            total+=value
        print("total value:",total)     
    elif choice==11:
        count=0
        for medicine in medicines:
            count+=medicine["count"]
        print("total count:",count)    
    elif choice==12:
        break
        
                