# f =open("newfile.txt",'w')
# f.write("saksham")
# f.close

# f=open("newfile.txt",'a')
# f.write("shreya roy")
# f.close

# f =open("newfile.txt",'r')
# print(f.read())
# f.close
#                                 #   1 method of python
# f=open("newfile.txt",'r')
# print(f.read())
# f.close

# f=open("newfile.txt",'r')
# print(f.readline())               #particular line read in python syntax
# f.close                

# f=open("newfile.txt",'r')
# print(f.readlines(18))      # read into list of any data of file
# f.close

# f=open("newfile.txt",'w')
# f.write("shriyanka")
# f.close

# f=open("newfile.txt",'w')
# f.writelines(["shreya roy\n","tom\n","jerry\n"])     # multiple data stored in strings as list
# f.close

# file=open("newfile.dat",'wb')
# file.write(b"hello badboy")
# # file.close                             binary num of string write in python

# with open("newfile.txt",'r') as file:
#     file = file.read()
#     print(file)
# #                                           blocks end automatically
# with open("newfile.dat",'r') as file:
#     file = file.read()
#     print(file)

# with open("newfile.txt","w") as files:
#     files=files.write("abhishek roy")
#     print(files)

# import csv
# data=[['name','age','grade'],
#       ['guru',18,'A'],
#       ['manak',19,'B'],
#       ['raavi',19,'A']]

# with open('student.csv','w',newline='')as file:
#     write = csv.writer(file)
#     write.writerows(data)

# with open('student.csv','r')as file:
#     read =csv.reader(file)
#     for row in read:
#         print(row)

# class Animal:
#     def Dog(self,name,age):
#         self.name=name
#         self.age=age

#     def Cat(self,name,age):
#         self.name=name
#         self.age=age

#     # def get_details(self):
#     #     print(f"His name is {self.name} and his age {self.age}")

# Pet = Animal()
# Pet.Dog("jonty",2)
# Caf = Animal()
# Caf.Cat("jassy",2)

# class Animal:
#     def Dog(self):
#         print('Dog')

#     def Cat(self):
#         print('Cat')

# obj = Animal()
# obj.Dog()
# Ott = Animal()
# Ott.Cat()

# class student:
#     school_name = "NSTI Dehradun "

#     def __init__(self,name,age,gender):
#         self.name=name
#         self.age=age
#         self.gender=gender

#     def get_details(self):
#         print(f" Her name is {self.name} and age is {self.age} yrs and gender category {self.gender}")

# O = student("sandy",21,"Male")
# O.get_details()
# P = student("sayco",20,"Male")
# P.get_details()

# class grandfather:
#     def __init__(self,name):
#         self.name = name
#         self.surname="waliya"

# class father(grandfather):
#     def __init__(self, name,job,bussiness):
#         super().__init__(name)
#         self.job=job
#         self.bussiness=bussiness

#     def output(self):
#         print(f"{self.name} {self.surname} {self.job} {self.bussiness}")

# class child(grandfather):
#     def __init__(self, name, job,post):
#         super().__init__(name)
#         self.job=job
#         self.post=post

#     def get_details(self):
#         print(f"her is {self.name} {self.surname} and job {self.job} and post also {self.post}")

# obj=child("saksham","Govt.Emplooyee","DGP")
# obj.get_details()
# opt=father("syco","privat sec.","shopping mall")
# opt.output()

# from abc import ABC ,abstractclassmethod

# class Father :
#     def __init__(self):
#         self.__salary = 100000

#     abstractclassmethod
#     def __upi(self,ammount):
#         self.__salary -=ammount

#     abstractclassmethod
#     def __send_recepit(self):
#         print(f"current balance is : {self.__salary}")

#     abstractclassmethod
#     def main(self):
#         ammount=int(input("Enter the ammount : "))
#         self.__upi(ammount)
#         self.__send_recepit()

# father = Father()
# father.main()

# class father:
#     def travel(self):
#         print("Father goes office in bus")

# class son:
#     def travel(self):
#         print("Son goes to the office in car")

# son().travel()
# father().travel()
    
# class caculator:
#     def add(self,a,b):
#         return a + b

#     def add(self,a,b,c):
#         return a+b+c

# c =caculator()
# c.add(2,3,4)
# print(c.add(2,3,4))

# class Cash:
#     def pay(self,ammount):
#         print(f"{ammount} is paid via csah")

# class upi:
#     def pay(self,ammount):
#         print(f"{ammount} is paid via online")

# def checkout(method,ammount):
#     method.pay(ammount)

# checkout(upi(),5000)
# checkout(Cash(),2590)

# class Father :
#     def __init__(self):
#         self.__salary =100000

#     def __upi(self,ammount):
#         self.__salary -=ammount

#     def __send_receipt(self):                            #Data abstraction in python for private 
#         print(f"Current balance is {self.__salary}")

#     def main(self):
#         ammount =int(input("Enter the ammount : "))
#         self.__upi(ammount)
#         self.__send_receipt()

# father =Father()
# father.main()


















































































































































































































































































































































































































































































