from datetime import datetime
import time
import math


import file_module
import math_module
from package import utility

while True:
    print("\n=======PR-7 PROJECT======")
    print("1.Date and time")
    print("2.math module")
    print("3.random")
    print("4.UUID")
    print("5.file module")
    print("6.dir()")
    print("7.exit")


    choice = input ("enter your choice:")
    if choice == "1":
        print("current date and time:",datetime.now())
        print("formatted date:",datetime.now().strftime("%d-%m-%y"))
        print("countdown")
        for i in range(4,0,-1):
            print(i)
            time.sleep(1)
    elif choice =="2":
        print("\n1.addition")
        print("2.square root")
        print("3.factorial")
        print("4.area of circle")

        ch = input("enter choice:")
        if ch == "1":
            math_module.addition()
        elif ch == "2":
            math_module.square_root()
        elif ch == "3":
            math_module.factorial()
        elif ch =="4":
            math_module.area_of_circle()
    
    elif choice == "3":
        print("\n1.random number ")
        print("2.otp")
        print("3.password")
        
        ch = input("enter choice:")

        if ch =="1":
            utility.random_number()
        elif ch =="2":
            
            utility.otp()
        elif ch =="3":
            utility.password()

    elif choice =="4":
        utility.unique_id()

    elif choice =="5":
        print("\n1.write file")
        print("2.read file")
        print("3.append file")    

        ch = input("enter choice:")
        if ch == "1":
            file_module.write_file()
        elif ch =="2":
            file_module.read_file()
        elif ch == "3":
            file_module.append_file()

    elif choice == "6":
        print(dir(math))
    elif choice == "7":
        print("thank you")
        break
    else:
        print("invalid choice")                      


         

                       


