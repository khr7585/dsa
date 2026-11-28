#1. VARIABLES-A variable is a container that stores data in memory.
#example
# name="hemanth"
# age=21

#2.DATA TYPES
# x = 10    #integer
# price=99.99   #float
# name="hemanth"    #string
# isLoggedIn=True      #boolean
# numbers=[10,20,30]    #list
# dictionary={"name":"hemanth","age":21}   #dictionary

#3.IF-ESLE
#syntax
# if condition:
#     statement
# else:
#     statement
#example
# age=20
# if age>=18:
#     print("major")
# else:
#     print("not major")

#4.LOOPS
#FOR LOOP
# for i in range(5):
#     print(i)
#WHILE LOOP
# count=1
# while count<=5:
#     print(count)
#     count+=1

#5.FUNCTIONS-function helps reuse code
# Syntax
# def function_name():
#     statements
# example
# def greet():
#     print("hello");
# greet()

# FUNCTION WITH PARAMETERS
# def fun(a,b):
#     return a+b
# print(fun(2,3))

#6.LISTS(ARRAYS)-Lists store multiple values in one variable.
# numbers=[10,20,30]
# print(numbers[1])

# ADDING ELEMENTS
# numbers=[10,20,30]
# numbers.append(50)
# print(numbers)

# REMOVING ELEMENTS-removing last element
# numbers=[10,20,30]
# numbers.pop()
# print(numbers)

# LENGHT
# numbers=[1,2,3,4]
# print(len(numbers))

# 7.DICTIONARIES(HASH MAPS)- a dictionary key value pairs.
# student={
#     "name":"hemanth",
#     "age":22
# }

#access value
# print(student["name"])

# add new Value
# student["college"]="siet"
# print(student)

# update
# student["age"]=21
# print(student)

# 8.STRINGS-strings are sequences of characters
# name="hemanth"

# access characters
# print(name[1])

# length
# print(len(name))

# slice
# print(name[0:3])

# loop through String
# for ch in name:
#     print(ch)

# BASIC FILE HANDLING-used to read from and write to files
#WRITING
# with open("dsa.txt","w")as file:
#     file.write("hello world")

# READING
# with open("dsa.txt","r") as file:
#     print(file.read())