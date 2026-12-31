# import math
# number=[1,2,3,4,3,2,1,5,4,6,6,4,7]
# factorial=[math.factorial(i) for i in number]
# print(factorial)

# number=[1,2,3,4,3,2,1,5,4,6,6,4,7]
# lyce=[]
# for i in number:
#     if lyce  in lyce:
#         lyce.append(lyce) 

# tept=float(input("Enter the temptrature in celcius : "))
# fehrihneit=((tept * 5)/9) + 32
# kelvin=tept + 273.15
# print(f"Temprature in fehrihneit {fehrihneit}")
# print(type(fehrihneit))
# print(f"Temprature in kelvin {kelvin}")
# print(type(kelvin))

# lenght=float(input("Enter the lenght in cm : "))
# lent_01= (0.01 * lenght)
# lent_02= ( 0.39 * lenght)
# print(f"lenght in {lent_01} meter ")
# print(type(lent_01))
# print(f"lenght in {lent_02} inch ")
# print(type(lent_02))

# print("Lenght in meter : ",lenght//100)
# print("lenght in centimrter : ", lenght%100)
# print("lenght in sqr lenght : ", lenght**2)

# name_id=(input("Enter the user input: "))
# print((name_id))

#! How to create Isocles triangle in python code:
# def shape():
#     n=4
#     for i in range(1,n+1):
#         for j in range(n-i):
#             print(" ",end="")

#         for j in range(1,i+1):
#             print(j,end="")

#         for j in range(i-1,0,-1):
#             print(j,end="")
#         print()
# shape()

# find the second largest number in python
# def second_largest():
#     numbers=[7,45,56,77,98,9,33,222]
#     first=second=None
#     for num in numbers:
#         if first is None or num>first:
#             second=first
#             first=num

#         elif num != first and (second is None or num>second):
#             second=num
#     return second

# print(second_largest())

# check vaild password at least character 
# def vaild_password(pw:str) ->bool:
#     if len(pw)<8 or " " in pw:
#         return False

#     has_upper=has_lower=has_digit=False
#     for ch in pw:
#         if ch.isupper():
#             has_upper=True
#         elif ch.islower():
#             has_lower=True
#         elif ch.isdigit():
#             has_digit=True

#     return has_upper and has_lower and has_digit

# pw="Syco@1212"
# print(vaild_password(pw))


# import mysql.connector

# mydb = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="1234",
#     database="factory"
# )

# if mydb.is_connected():
#     print("MySQL Connected Successfully!")

# mydb.close()

# import pandas as pd

# # Create a series
# s = pd.Series([10, 20, 30, 40])

# # Create a DataFrame
# data = {
#     "Name": ["Aman", "Rahul", "Saksham", "Rohit"],
#     "Age": [18, 19, 18, 20],
#     "Marks": [85, 90, 95, 80]
# }

# df = pd.DataFrame(data)

# print(df)

# Q1. Electricity Bill Calculator

# Write a function calculate_bill(units) that returns the total bill using these rates:

# First 100 units: ₹5 per unit
# Next 100 units: ₹7 per unit
# Above 200 units: ₹10 per unit
# If the bill is more than ₹2000, add a 5% surcharge

# Q2. Start with a balance of ₹5000. Show this menu repeatedly until the user exits:

# 	1. Check Balance   2. Deposit   3. Withdraw   4. Exit

# Write deposit(balance, amount) and withdraw(balance, amount). Each must return the updated balance.

# Rules:

# A deposit must be greater than 0
# A withdrawal must be greater than 0 and a multiple of 100
# At least ₹500 must remain after a withdrawal
# After 3 invalid menu choices in total, the program stops




