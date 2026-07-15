# def greet():
#     print('hello world')
# greet()
# def add (a,b):
#     print(a+b)
# a=int(input("enter value"))
# b=int(input("enter second value"))
# add(a,b)
# def add():
#     num1= int(input("enter value"))
#     num2= int(input("enter second value"))
#     sum = num1+ num2
#     return sum
# sum1 = add()
# print(sum1)
# sum2= add()
# print(sum2)
# print(add())
# def add(a,b):
#     return a+b
# num1 = int(input("enter value:"))
# num2 = int(input("enter second value"))
# sum1 = add(num1, num2)
# num3 = int(input("enter value"))
# num4 = int(input("enter value"))
# sum2 = add(num3, num4)
# print(add(sum1, sum2))
# def sum(a,b):
#     print(a+b)
# sum(25,10)
# def sum(a=7,b=5):
#     print(a+b)
# sum(3,5)
# def display(*args):
#     for i in args:
#         print(type(args))
#         print(i)
# display(1,2,3,5,7)
# def display(*args):
#     for i in args:
#         print(i)
#     print(type(args))
# nums = eval(input("enter a list:"))
# print(type(nums))
# display(nums)
# def sum(a,b=20,c=0)
#     print(a*b*c)
# sum(a,b=20)
# def display(**kwargs):
#     for i, j in kwargs.items():
#         print(i, '=', j)
# display(Name= 'Harsh', Age= 25, Salary= '26k')
#  Recurssion case
# def square(a):
#  return a*a
#     a= 5
#     print(square(a))

# def counter(n):
#     n = 5
#     print(n)
#     if n == 0:
#         return 0
# return counter(n)
# def fact(n):
#     if n==1 or n==0:
#         return 1 
#     return n * fact(n-1)
# a = int(input("enter number="))
# print(fact(a))
# Higher order function 
# Reduce 
# from functools import reduce
# def add(a,b):
#     return a+b
# a = [1,2,3,4,5]
# print(reduce(add,a,5))
#output in single value
# Lambda Functionn
# z = lambda n :  n**2
# print(z(15))
# from functools import reduce 
# a = [1,2,3,4,5,6]
# print(reduce(lambda x, y : x+y , a))
# def calculate (n):
#     result = n+5
# calculate (25)
# print(result)
school = "abc"
# def show():
#     print('school is', school) 

# print(show)
# num = 25
# def incr(n):
#     global result
#     result = n+5
# incr(num)
# print(result)
# print(incr(num))

