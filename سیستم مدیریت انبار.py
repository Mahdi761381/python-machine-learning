import os 
os.system("cls")
products=[
    {"name":"mouse","price":400000,"count":15,"category":"computer"},
    {"name":"keyboard","price":500000,"count":4,"category":"computer"},
    {"name":"A36","price":800000,"count":10,"category":"mobile"},
    {"name":"A56","price":900000,"count":0,"category":"mobile"}
]
while True:
    print("1.show products")
    print("2.add products")
    print("3.delete products")
    print("4.search products")
    print("5.update price")
    print("6.increase count of products")
    print("7.decrease count of products")
    print("8.show products of count<=5")
    print("9.show medicines of count=0")
    print("10.show expensive medicine")
    print("11.balance of products") 
    print("12.show all products")
    print("13.exit")
    choice=int(input("enter option:"))
    if choice==1:
        print(products)
    elif choice==2:
        name_product=input("enter name product for add:")
        price_product=int(input("enter price product for add:"))
        count_product=int(input("enter count product for add:"))
        category_product=input("enter category product for add:")
        products.append({"name": name_product,"price":price_product,"count":count_product,"category":category_product})    
        if name_product in products:
            print("already in list")
        else:
            print("added") 
    elif choice==3:
        name=input("enter name product for delete:")
        for i in range(len(products)):
            if products[i]["name"]==name:
                print(products[i])
                products.pop(i)
                print("deleted")
                break                   
    elif choice==4:
        name_product=input("enter name product for search:")
        for i in products:
            if i["name"]==name_product:
                print(i)
                break
        else:
                print("not found this product")  
    elif choice==5:
        name=input("enter name product:")
        for product in products:
            if product["name"]==name:
                new_price=int(input("enter new price:"))
                product["price"]=new_price
                print("updated")
                break
        else:
            print("not found") 
    elif choice==6:
        name=(input("enter name of product:"))
        for product in products:
            if product["name"]==name:
                new_count=int(input("enter new count:"))
                product["count"]=new_count
                print("updated")
                break
        else:
            print("not found")       
    elif choice==7:
        name=input("enter name product:")
        for product in products:
            if product["name"]==name:
                count=int(input("how many to sell?:"))
                if count<=0:
                    print("invalid number")
                elif count>product["count"]:
                    print("not enough")
                else:
                    product["count"]-=count
                    total=count*product["price"]
                    print("total price",total)
                    print("remaining:",product["count"])
                    break
        else:
            print("not found")  
    elif choice==8:
        total=0
        for product in products:
            if product["count"]<=5:
                print("name:",product["name"])
                print("price:",product["price"])
                print("count:",product["count"])
                print("category:",product["category"])
                total=total+1
                break
        else:
            print("error")  
    elif choice==9:
        for product in products:
            if product["count"]==0:
                print("name:",product["name"])
                print("price:",product["price"])
                print("count:",product["count"])
                print("category:",product["category"]) 
                break
        else:
            print("error")
    elif choice==10:
        if len(products)==0:
            print("no product")
        else:
            expensive=products[0]
            for product in products:
                if product["price"]>expensive["price"]:
                    expensive=product
            print("most expensive:",expensive["name"])
            print("price",expensive["price"])    
    elif choice==11:
        total=0
        for product in products:
            value=product["price"]*product["count"]
            print(product["name"],";",value)
            total+=value
        print("total value:",total) 
    elif choice==12:
        count=0
        for product in products:
            count+=product["count"]
        print("total count:",count)   
    elif choice==13:
        break
                                                                    