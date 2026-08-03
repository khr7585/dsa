# IF-ELSE
# 4.CHECK IF A NUMBER IS EVEN OR ODD
num=int(input("enter a number:"))
if num%2==0:
    print("it is a even number")
else:
    print("it is a odd number")
    
#5.FIND THE LARGEST OF THREE NUMBERS
num1=int(input("enter a first number:"))
num2=int(input("enter a second number:"))
num3=int(input("enter a third number:"))
if num1>=num2 and num1>=num3:
    print(num1 ,"is a largest number")
elif num2>=num1 and num2>=num3:
    print(num2 ,"is a largest number")
else:
    print(num3,"is a largest number")
    
#6.CHECK IF A YEAR IS A LEAP YEAR
year=int(input("enter a year:"))
if year%400==0 or (year%4==0 and year%100!=0):
    print("it is a leap year")
else: 
    print("it is not a leap year")
    
#7.CHECK WHETHER A PERSON IS ELIGIBLE TO VOTE
age=int(input("enter a age:"))
if age>=18:
    print("person is eligible to vote")
else:
    print("person is not eligible to vote")