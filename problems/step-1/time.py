# 1.ARRAY ACCESS-find the complexity
# numbers=[10,20,30,40,50]
# print(numbers[3])
# output=40
# Big O(1)-constant time

# 2.SINGLE LOOP
# n=10
# for i in range(i):
#     print(i)
#  Big O(n)-linear time   

# 3.TWO SEPARATE LOOPS
# n=10
# for i in range(n):
#     print(i)
# for j in range(n):
#     print(j)
# Big O(n)-linear time

# 4.NESTED LOOPS
# n = 5
# for i in range(n):
#     for j in range(n):
#         print(i, j)
# Big O(n2)-quadratic time

# 5.WHILE LOOP
# n = 16
# while n > 1:
#     n = n // 2
# O(log n)-logarthemic time

# UNDERSTANDING BIG O
# 6.LOOP+PRINT
# n = 10
# for i in range(n):
#     print(i)
# print("Hello")
# O(n)-linear time

# 7.NESTED LOOP WITH CONSTANT VALUE
# n = 10
# for i in range(n):
#     for j in range(5):
#         print(i, j)
# O(n)-linear time

# 8.INNER LOOP DEPENDS ON OUTER LOOP    
# n = 10
# for i in range(n):
#     for j in range(i):
#         print(i, j)
# O(n2)-quadratic time

# 9.WHILE LOOP
# n = 100
# while n > 0:
#     n -= 1
# O(n)-linear time

# 10.DIVIDE BY 2
# n = 32
# while n > 1:
#     n = n // 2
# O(logn n)-logarthemic time