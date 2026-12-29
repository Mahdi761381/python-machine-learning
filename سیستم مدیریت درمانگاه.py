import os
os.system("cls")
appointments=[
    {"patient":"mahdi","doctor":"dr.ghorbani","date":"1405/8/18","time":"10;30","status":"active"},
    {"patient":"ali","doctor":"dr.askari","date":"1405/11/6","time":"10:00","status":"active"},
    {"patient":"reza","doctor":"dr.talebi","date":"1405/10/20","time":"11:00","status":"inactive"},
    {"patient":"hamed","doctor":"dr.askari","date":"1405/9/15","time":"14:00","status":"active"},
]
while True:
    print("1.show appointment")
    print("2.add appointment")
    print("3.delete appointment")
    print("4.search  appointment based on patient")
    print("5.swarch appointment based on doctor name")
    print("6.update date")
    print("7.update time")
    print("8.cancel appointment")
    print("9.show appointment special doctor")
    print("10.show all appointment ")
    print("11.show cancel appointment")
    print("12.exit")
    choice=int(input("enter option:"))
    if choice==1:
        print(appointments)
    elif choice==2:
        patient=input("enter name of patient:")
        doctor=input("enter name of doctor:")
        date=input("enter date of appointment:")
        time=input("enter time of appointment:")
        status=input("enter status of appointment:")   
        appointments.append({"patient": patient,"doctor":doctor,"date":date,"time":time,"status":status})    
        if patient in appointments:
            print("already in list")
        else:
            print("added") 
    elif choice==3:
        name=input("enter name patient for delete:")
        for i in range(len(appointments)):
            if appointments[i]["patient"]==name:
                print(appointments[i])
                appointments.pop(i)
                print("deleted")
                break     
    elif choice==4:
        name_patient=input("enter name patient for search:")
        for i in appointments:
            if i["patient"]==name_patient:
                print(i)
                break
        else:
                print("not found this patient") 
    elif choice==5:
        name_doctor=input("enter name doctor for search:")
        for i in appointments:
            if i["doctor"]==name_doctor:
                print(i)
                break
        else:
                print("not found this doctor")  
    elif choice==6:
        name=input("enter name appointment:")
        for appointment in appointments:
            if appointment["patient"]==name:
                new_date=input("enter new date:")
                appointment["date"]=new_date
                print("updated")
                break
        else:
            print("not found") 
    elif choice==7:
        name=input("enter name appointment:")
        for appointment in appointments:
            if appointment["patient"]==name:
                new_time=input("enter new time:")
                appointment["time"]=new_time
                print("updated")
                break
        else:
            print("not found") 
    elif choice==8:
        name=input("enter patient name :")          
        for appointment in appointments:
            if appointment["patient"]==name:
                if appointment["status"]=="inactive":
                    print("already canceled")
                else:
                    appointment["status"]="inactive"
                    print("appointment canceled")  
        else:
            print("patient not found")   
    elif choice==9:
        name=input("entetr doctor name:")
        count=0
        for appointment in appointments:
            if  appointment["doctor"]==name:
                print(appointment["patient"],appointment["date"],appointment["time"],appointment["status"])
                count=count+1
                if count==0:
                    print("doctor not found")
                else:
                    print("number of appointments:",count)   
    elif choice==10:
       print("number of all appointments",len(appointments)) 
    elif choice==11:
        count=0
        for appointment in appointments:
            if appointment["status"]=="inactive":
                print(appointment["patient"],appointment["doctor"],appointment["date"],appointment["time"])
                count=count+1
        if count==0:
            print("no cancel appointment") 
    elif choice==12:
        break                                                                   