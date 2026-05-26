from enum import unique
from wsgiref.util import setup_testing_defaults

# a=int(input("enter a number"))
# for i in range(1,11):
#       b=i*a
#       print(i,"*",a,"=",b)

# for i in range(1,11):
#       if i==3:
#          break
#       print(i)

# for i in range(1,11):
#       if i==3:
#             continue
#       print(i)

# name="futura"
# print(name[3])

# name="futura calicut"
# newstr=name[::3]
# print(newstr)


# txt="hello ,welcome to my world"
# print(txt.startswith("hello"))
#
# txt="hello world"
# print(txt.upper())

# txt="hello world"
# print(txt.lower())

# txt="futura calicut"
# print(txt.replace("calicut","kochi"))


# txt="futura calicuta"
# print(txt.split())

# QUSTIANS ANSWER

# txt="hello world"
# print(txt.upper())

# a=int(input("enter a number"))
# if a==0:
#     print("the number is zero")
# elif a<=0:
#     print("the number is -ve")
# elif a>=0:
#       print("the number is +ve")

# fruits=["apple","banana","mango",10,50]
# print(fruits)

# fruits=["apple","banana","mango",10,50]
# print(fruits[1:3])

# a=["apple","banana","cherry"]
# b=[1,2]
# a.extend(b)
# print(a)



# 3.del()

# abc=["apple","banana","cherry",4,6,9]
# del abc[1:3]
# print(abc)

# 4.clear()

# thislist = ["apple", "banana", "cherry"]
# thislist.clear()
# print(thislist)

# numbers = [1,2,3,4,5,6,7]
# print(numbers)

# numbers = [1,2,3,4,5,6,7]
# numbers.append("apple")
# print(numbers)

# fruits=('apple',55,'banana',85)
# fruits_list=list(fruits)
# fruits_list.append("grape")
# fruits=tuple(fruits_list)
# print(fruits)

# 1.add()


# 2.update()

# x={"apple","banana","cherry"}
# y={"pineapple","mango","cherry"}
# x.update(y)
# print(x)

# pop()

# x={"apple","banana","cherry"}
# x.clear()
# print(x)
# del()
# q=10

# remove()

# x={"apple","banana","cherry",10}
# x.remove("xyz")
# print(x)

# abc={1,2,2,3,4,4,5}
# b=set(abc)
# abc=list(b)
# print(abc)

# diffrence()

# x={"google","microsoft","apple","banana"}
# y={"apple","banana","cherry"}
# z=x.difference(y)
# print(z)

# symmtric_diffreence()

# x={"apple","banana","orange","microsoft"}
# y={"apple","google","microsoft","grapes"}
# z=x.symmetric_difference(y)
# print(z)


# 1.values

# students={"name":"xyz","mark":"85","place":"calicut"}
# print(students)
# for i in students.values():
#     print(i)

# 2.items

# students={"name":"xyz","mark":"85","place":"calicut"}
# print(students)
# for i in students.items():
#     print(i)

# 3.keys()

# students={"name":"xyz","mark":"85","place":"calicut"}
# print(students)
# for i in students.keys():
#     print(i)

 # thisdict={"brand":"ford","color":"red","year":1961}
 # thisdict["price"] = 2000000
 # print(thisdict)
 #
# car={"brand":"bmw","color":"black","year":2018}
# print(car)
# car.pop("brand")
# print(car)




# def add():
#     a=10
#     b=20
#     c=30`
#     z=a+b+c/3
#     print(z)
# add()


# def even_total():
#      total=0
#      for i in range (1,11):
#         if i % 2 == 0:
#             total+=i
#      print(total)
# even_total()
#
# def add():
#     sum=0
#     for i in range(1,11):
#         sum+=i
#         print(sum)
#
# add()

# def add():
#     sum=0
#     for i in range(1,11):
#         sum+=i
#         print(sum)
#
# add()

# def add(a, b):
#     c=a+b
#     print(c)
#
# add(20,80)

# add(30,40)

# def add(a,b):
#     c=a+b
#     print(c)
#     return a
#
# data=add(50,40)
# print(data)

# x=10
# y=0
# try:
#     z=x/y
#     print(z)
# except ZeroDivisionError:
#     y=1
#     z=x/y
#     print(z)
# except TypeError:
#     print ("type error")
# except:
#     print("error")


# x=["apple","orange","banana"]
#
# try:
#     print(x[3])
# except IndexError:
#print("index error"


# file=open(r'C:\Users\Dell\OneDrive\Desktop\demo.txt','r')
# file.read()
# file.close()
#
# string="hello world "
# count=len(string.replace(" ",""))
# print(count)

# try:
#     file=open(r'C:\Users\Dell\OneDrive\Desktop\txt.txt','r')
#     data=file.read()
#     print(data)
#     file.close()
# except fileNotFoundError:
#     print("File not found")

# class student:
#     def method1(self):
#         print("method1")
#
# obj=student()
# obj.method1()
#
# obj1=student()
# obj.method1()

# class student:
#     def method1(self):
#         print("method1")
#     def method2(self):
#         print("method2")
# obj = student()
# obj.method1()
# obj.method2()
# obj1=student()
# obj.method1()

# class student:
#     def __init__(self,name,mark):
#         self.name=name
#         self.mark=mark
#
#     def method1(self):
#         print("method1")
#
#     def method2(self):
#         print("method2")
#
# obj=student("Devan",75)
# obj1=student("Anvida",85)


# class BankAccount():
#
#     def __init__(self,owner,balance=0):
#         self.owner=owner
#         self.balance=balance
#         print(self.balance)
#
#     def deposit(self,amount):
#         self.balance+=amount
#         print(self.balance)
#
#     def withdraw(self,amount):
#         if amount>self.balance:
#                print("insuficient balance")
#         else:
#             self.balance-=amount
#
# obj=BankAccount("Devan",1000)
# obj.deposit(500)
# obj.withdraw(2500)


# class Vehicle:
#     def start(self):
#         print("Vehicle started")
#
# class Car(Vehicle):
#     def drive(self):
#         print("Car is driving")
#
# c = Car()
#
# c.start()
#
# c.drive()

# class Parent:
#     def input_name(self):
#         self.name = input("Enter student name: ")
#
# class Student(Parent):
#     def input_mark1(self):
#         self.mark1 = float(input("Enter mark of subject 1: "))
#         self.mark2 = float(input("Enter mark of subject 2: "))
#
#     def calculate(self):
#         self.total = self.mark1 + self.mark2
#         self.average = self.total / 2
#
#     def display(self):
#         print("\nStudent Name:", self.name)
#         print("Total Mark:", self.total)
#         print("Average Mark:", self.average)
#
# obj = Student()
# obj.input_name()
# obj.input_mark1()
# obj.calculate()
# obj.display()

# class Employee:
#     def input_name(self):
#         self.name = input("Please enter your name: ")
#
# class Child(Employee):
#     def input_salary(self):
#         self.salary = int(input("Please enter your salary: "))
#         self.amount = int(input("Please enter your amount: "))
#
#     def calculate_salary(self):
#         self.total_salary = self.salary + self.amount
#
#     def display(self):
#         print("Employee name:", self.name)
#         print("Total salary:", self.total_salary)
#
# obj = Child()
# obj.input_name()
# obj.input_salary()
# obj.calculate_salary()
# obj.display()

# class parrot:
#     def fly(self):
#         print('parrot can fly')
#
#     def swim(self):
#             print('parrot cant fly')
#
#
# class college:
#     def department(self,dpt_name):
#         print("parent method",dpt_name)
#
# class student(college):
#     def department(self,dpt_name):
#         super().department("DS")
#         print("child method",dpt_name)
#
#
#     obj=student()
#     obj.department("CSS")


# sum=0
# for i in range(100,201):
#     sum+=i
# print(sum)

# list=[1,2,3,4,5,6,7,8,9,10]
# even=[i+2 for i in list if i%2==0]
# print(even)

# num=[10,-2,5,-7,8,-1]
# x=[i for i in num if i>0]
# print(x)

# set1={1,2,3,4,5}
# for i in list(set1):
#     if i%2==0:
#         even.append(i)
# print(even)

# students={"name":"devan","mark":80}
# stud_detail={i.upper():j for i,j in students.items()}
# print(stud_detail)

# Create a list of numbers divisible by 2.

