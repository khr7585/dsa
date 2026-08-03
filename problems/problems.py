#LOOPS
#8.PRINT NUMBERS FROM 1 TO 100
for i in range(1,101):
    print(i)
    
#9.PRINT THE MULTIPLICATION TABLE OF A GIVEN NUMBER
num=int(input("enter a number:"))
for i in range(1,11):
    print(num,"*",i,"=",num*i)
    
#10.FIND THE SUM OF THE FIRST N NATURAL NUMBERS
n=int(input("number of natural numbers:"))
sum=0
for i in range(1,n+1):
    sum=sum+i
print("sum=",sum)
    
#11.FIND THE FACTORIAL OF A NUMBER
num=int(input("enter a number:"))
sum=0
for i in range(1,num+1):
    sum=sum*i
print("factorial=",sum)

#12.REVERSE A NUMBR
num=int(input("enter a number:"))
reverse=0
while num>0:
    digit=num%10
    reverse=reverse*10+digit
    num=num//10
print("reversed number=",reverse)