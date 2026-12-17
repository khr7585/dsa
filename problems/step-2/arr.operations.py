# INSERTION
# 1.Insert a value at a given index without using insert().
# [1, 2, 4, 5], index=2, value=3 → [1, 2, 3, 4, 5]
# arr=[1,2,4,5]
# position=2
# value=3
# arr.append(0)
# for i in range(len(arr)-1,position,-1):
#     arr[i]=arr[i-1]
# arr[position]=value
# print(arr)

# 2.Insert a value at the beginning of an array.
# [2, 3, 4], value=1 → [1, 2, 3, 4]
# arr=[2,3,4]
# value=1
# arr.append(0)
# for i in range(len(arr)-1,0,-1):
#     arr[i]=arr[i-1]
# arr[0]=value
# print(arr)

# 3.Insert a value at the end of an array (without append()).
# [1, 2, 3], value=4 → [1, 2, 3, 4]
# arr=[1,2,3]
# value=4
# new_arr=[0]*(len(arr)+1)
# for i in range(len(arr)):
#     new_arr[i]=arr[i]
# new_arr[len(arr)]=value
# print(new_arr)

# 4.Insert a value into a sorted array so it stays sorted-O(n)
# [1, 3, 5, 7], value=4 → [1, 3, 4, 5, 7]
# arr=[1,3,5,7]
# value=4
# for i,num in enumerate(arr):
#     if num>value:
#         arr.insert(i,value)
#         break
# else:
#     arr.append(value)
# print(arr)

# DELETION
# 5.Delete the element at a given index without using pop() or del-O(n)
# [1, 2, 3, 4, 5], index=1 → [1, 3, 4, 5]
# arr=[1,2,3,4,5]
# index=1
# for i in range(index,len(arr)-1):
#     arr[i]=arr[i+1]
# arr=arr[:len(arr)-1]
# print(arr)

# 6.Delete the first occurrence of a given value.
# [4, 7, 2, 7], value=7 → [4, 2, 7]
# arr=[4,7,2,7]
# value=7
# for i in range(len(arr)):
#     if arr[i]==value:
#         for j in range(i,len(arr)-1):
#             arr[j]=arr[j+1]
#         arr=arr[:-1]
#         break
# print(arr)

# 7.Delete the last element, then the first element-O(n)
# [1, 2, 3, 4] → [2, 3]
# arr=[1,2,3,4]
# arr=arr[:-1]
# for i in range(len(arr)-1):
#     arr[i]=arr[i+1]
# arr=arr[:-1]
# print(arr)

# 8.Delete all occurrences of a value, in place-O(n)
# [3, 2, 3, 4, 3], value=3 → [2, 4]
# arr=[3,2,3,4,3]
# value=3
# j=0
# for i in range(len(arr)):
#     if arr[i]!=value:
#         arr[j]=arr[i]
#         j+=1
# arr=arr[:j]
# print(arr)

# 9.Return the index of the first occurrence of a target, or -1 if not found.
# [7, 3, 9, 3], target=3 → 1
# arr=[7,3,9,3]
# target=3
# result=-1
# for i in range(len(arr)):
#     if arr[i]==target:
#         result=i
#         break
# print(result)

# 10.Return the index of the last occurrence of a target-O(1)
# [1, 4, 2, 4], target=4 → 3
# arr=[1,4,2,4]
# target=4
# result=-1
# for i in range(len(arr)-1,-1,-1):
#     if arr[i]==target:
#         result=i
#         break
# print(result)

# 11.Count how many times a target appears-O(n)
# [2, 5, 2, 2, 8], target=2 → 3
# arr=[2,5,2,2,8]
# target=2
# count=0
# for i in range(len(arr)):
#     if arr[i]==target:
#         count+=1
# print(count)

# 12.Return all indices where the target appears-O(n)
# [1, 2, 1, 3, 1], target=1 → [0, 2, 4]
# arr=[1,2,1,3,1]
# target=1
# index=[]
# for i in range(len(arr)):
#     if arr[i]==target:
#         index.append(i)
# print(index)

# 13.Find the maximum and minimum using a single loop.
# [4, 9, 1, 7] → max=9, min=1
# arr=[4,9,1,7]
# max=arr[0]
# min=arr[0]
# for i in range(1,len(arr)):
#     if arr[i]>max:
#         max=arr[i]
#     if arr[i]<min:
#         min=arr[i]
# print("max=",max)
# print("min=",min)