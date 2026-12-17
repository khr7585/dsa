# 1.insertion-adding a new element to an existing array at a particular position
# time=beginnig-O(n),,middle=O(n),,end=O(1)*

# insert an element at the beginning-O(n)
# array=[1,2,3,4,5]
# array.insert(0,0)
# # element=0

# insert an element at given position-O(n) 
# array=[1,2,3,4,5,7,8]
# array.insert(2,30)
# # element=6
# # position=5

# insert an element at the end-O(1)
# array=[1,2,3,4,5]
# array.append(6)
# # element=6


# without built in function
# arr=[1,2,3,4,5]
# position=2
# value=7
# arr.append(0)
# for i in range(len(arr)-1,position,-1):
#     arr[i]=arr[i-1]
# arr[position]=value
# print(arr)

# 2.deletion-deletion means removing an element from an array
# time=beginning-O(n),,middle-O(n),,ene-O(1)

# removing by index-O(n)
# numbers=[10,20,30,40,50]
# numbers.pop(2)
# print(numbers)

# removing by number-O(n)
# arr=[1,2,3,4,5]
# arr.remove(3) 
# print(arr)

# removing last element-O(1)
# arr=[1,2,3,4,5]
# arr.pop() 
# print(arr)

# without built in function
# arr=[1,2,3,4,5]
# position=3
# for i in range(position,len(arr)-1):
#     arr[i]=arr[i+1]
# arr.pop()
# print(arr)

# 3.searching-finding whether a particular element exists in an array
# arr=[1,2,3,4,5]
# target=30
# if target in arr:
#     print("found")
# else:
#     print("not found")

# two types
# 1.linear search
# 2.binary search

# 4.linear search -searching technique that checks each element one by one until the target is found
# Time complexity:
# - Best case: O(1) – element found first.
# - Worst case: O(n) – element found last or not found.
# - Average case: O(n).

# arr=[1,2,3,4,5]
# target=4
# for i in range(len(arr)):
#     if arr[i]==target:
#         print("found at index:",i)
#         break