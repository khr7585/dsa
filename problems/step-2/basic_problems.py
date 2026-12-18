# 1. Reverse an Array-O(n)
# Problem: Reverse the array in place.
# [1, 2, 3, 4, 5] → [5, 4, 3, 2, 1]
# arr=[1,2,3,4,5]
# left=0
# right=len(arr)-1
# while left<right:
#     arr[left],arr[right]=arr[right],arr[left]
#     left+=1
#     right+=-1
# print(arr)

# 2. Find the Second-Largest Element-O(n)
# Problem: Find the second-largest value in one pass, without sorting.
# [12, 35, 1, 10, 34] → 34
# arr=[12,35,1,10,34]
# largest=float('-inf')
# second_largest=float('-inf')
# for num in arr:
#     if num>largest:
#         second_largest=largest
#         largest=num
#     elif num>second_largest and num!=largest:
#         second_largest=num
# if second_largest==float('-inf'):
#     print("second largest number does not exist")
# else:
#     print(second_largest)

# 3. Remove Duplicates-O(n)
# Problem: Remove duplicates from a sorted array in place and return the new length.
# [1, 1, 2, 2, 3] → [1, 2, 3], length = 3
# arr=[1,1,2,2,3]
# j=0
# for i in range(1,len(arr)):
#     if arr[j]!=arr[i]:
#         j+=1
#         arr[j]=arr[i]
# arr=arr[:j+1]
# print(arr)
# print("length=",len(arr))

# 4. Check Whether an Array Is Sorted
# Problem: Return True if the array is in ascending order.
# [1, 2, 5, 7] → True, [1, 5, 3] → False
# arr=[1,2,5,7]
# is_sorted=True
# for i in range(len(arr)-1):
#     if arr[i]>arr[i+1]:
#         is_sorted=False
#         break
# if is_sorted:
#     print("True")
# else:
#     print("False")
        
# arr=[1,5,3]
# is_sorted=True
# for i in range(len(arr)-1):
#     if arr[i]>arr[i+1]:
#         is_sorted=False
#         break
# if is_sorted:
#     print("True")
# else:
#     print("False")

# 5. Move All Zeros to the End-O(n)
# Problem: Move zeros to the end while keeping the order of non-zero elements.
# [0, 1, 0, 3, 12] → [1, 3, 12, 0, 0]
# arr=[0,1,0,3,12]
# position=0
# for i in range(len(arr)):
#     if arr[i]!=0:
#         arr[position]=arr[i]
#         position+=1
# while position<len(arr):
#     arr[position]=0
#     position+=1
# print(arr)