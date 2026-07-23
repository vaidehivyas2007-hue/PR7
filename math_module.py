# math_module.py

import math

def addition():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    ans  = num1 + num2
    print("addition =",ans)

def square_root():
    num = int(input("Enter number: "))
    ans = math.sqrt(num)
    print("square root =",ans)

def factorial():
    num = int(input("Enter number: "))
    ans = math.factorial(num)
    print("factorial =",ans)

def  area_of_circle():
    radius = float(input("Enter radius: "))
    ans = math.pi * radius * radius
    print("area of circle =",ans)            