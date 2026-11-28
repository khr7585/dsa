# TIME COMPLEXITY-how the execution time of an algorithm grows when the input size increases

# BIG O NOTATION-how an algorithms time or spcae requirements grow as the input size increases
# for i in range(n):
#     print(i)
# O(n)-linear time

# TYPES OF TIME COMPLEXITY
# 1.O(1)-constant time ->excution time does not depend on input size
# numbers=[1,2,3,4,5]
# print(numbers[2])

# 2.O(n)-linear time ->excution time grows proportionally with input size
# numbers=[1,2,3,4,5]
# for num in numbers:
#     print(num)

# 3.O(n2)-quadratic time ->usually occurs when you have a nested loop where both loops depend on the input size
n=5
# for i in range(n):
#     for j in range(n):
#         print(i,j)

# 4.O(log n)-logarithmic time ->input size gets reduced significantly at each step
# example:binary search
# Suppose you search for a number in a sorted list containing 100 elements. Instead of checking every element, Binary Search repeatedly divides the search space in half.
# 100 -> 50 -> 25 -> 12 -> 6 -> 3 -> 1

# 5.O(n log n)-linearthmic time ->commonly found in efiicient sorting algorithms
# examples:merge sort,heap sort,average-case quick sort

# 6.O(2n)-exponential time ->number of operations approximately doubles whenever the input size increases by one
# examples:fibonacci problems

# Big O	    Name	      Performance
# O(1)	    Constant	  Excellent
# O(log n)	Logarithmic	  Very Good
# O(n)	    Linear	      Good
# O(n log n)	Linearithmic  Moderate
# O(n²)	    Quadratic	  Slow for large inputs
# O(2ⁿ)	    Exponential	  Very Slow
# O(n!)	    Factorial	  Extremely Slow


# SPACE COMPLEXITY ->measures how additional memory usage grows with input size

# example:O(1)space->only a fixed number of extra variables are used
# num=10
# result=num*2
# print(result)

# example:O(n)space ->if the input contains 5 elements ,the new list contains 5 elemtns 
# numbers=[1,2,3,4,5]
# new_list=[]
# for num in numbers:
#     new_list.append(num*2)
# print(new_list)