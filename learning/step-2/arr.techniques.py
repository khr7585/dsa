# 1.prefix sum-is a tecnique where we create a new array that stores the cumulative sum of elements
# arr=[1,2,3,4,5]->prefix sum is ->arr[1,3,6,10,15]
# Use Prefix Sum when:
# - You need to calculate the sum of elements repeatedly.
# - You need to find the sum of a particular subarray.
# - You want to reduce repeated calculations.

# Example:
# arr=[1,2,3,4,5]
# prefix=[0]*len(arr)
# prefix[0]=arr[0]
# for i in range(1,len(arr)):
#     prefix[i]=prefix[i-1]+arr[i]
# print(prefix)

# find the sum of a subarray->Find the sum from index 1 to index 3.
# arr=[2,4,6,8,10]->prefix=[2,6,12,20,30]->output=18
# arr=[2,4,6,8,10]
# prefix=[2,6,12,20,30]
# left=1
# right=3
# if left==0:
#     result=prefix[right]
# else:
#     result=prefix[right]-prefix[left-1]
# print(result)

# 2.two pointers-is a technique where we use two variables to track two different positions in an array
# Usually:
# - One pointer starts at the beginning.
# - Another pointer starts at the end.
# - We move both pointers based on the problem condition.

# Use Two Pointers when:
# - You need to reverse an array.
# - You need to find pairs with a given target.
# - You need to check whether an array is a palindrome.
# - You need to compare elements from both ends.

# Example:reverse an array 
# arr=[10,20,30,40,50]
# left=0
# right=len(arr)-1
# while left<right:
#     temp=arr[left]
#     arr[left]=arr[right]
#     arr[right]=temp
#     left+=1
#     right-=1
# print(arr)

# Example:find pairs with a given target
# arr=[1,2,3,4,6]
# target=7
# left=0
# right=len(arr)-1
# while left<right:
#     total=arr[left]+arr[right]
#     if total==target:
#         print(arr[left],arr[right])
#         left+=1
#         right-=1
#     elif total<target:
#         left+=1
#     else:
#         right-=1

# Example:palindrome
# arr=[1,2,3,2,1]
# left=0
# right=len(arr)-1
# is_palindrome=True
# while left<right:
#     if arr[left]!=arr[right]:
#         is_palindrome=False
#         break
#     left+=1
#     right-=1
# if is_palindrome:
#     print("it is palindrome")
# else:
#     print("not palindrome")