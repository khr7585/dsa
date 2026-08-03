#13.CREATE A FUNCTION TO ADD TWO NUMBERS
def add(a,b):
    return a+b
print(add(2,3))

#14.CREATE A FUNCTION TO CHECK WHETHER A NUMBER IS PRIME
def is_prime(num):
    if num<2:
        return False
    for i in range(2,num):
        if num%i==0:
            return False
    return True
number=int(input("enter a number:"))
if is_prime(number):
    print("prime number")
else:
    print("not prime")
    
#15.CREATE A FUNCTION TO CALCULATE THE SQUARE OF A NUMBER
def square(num):
    return num*num
number=int(input("enter a number:"))
result=square(number)
print(result)