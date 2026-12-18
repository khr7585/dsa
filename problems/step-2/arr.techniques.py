# 1.Build the prefix array.
# [3, 1, 4, 1, 5] → [3, 4, 8, 9, 14]
# arr=[3,1,4,1,5]
# prefix=[0]*len(arr)
# prefix[0]=arr[0]
# for i in range(1,len(arr)):
#     prefix[i]=prefix[i-1]+arr[i]
# print(prefix)

# 2.Subarray sum. Using a prefix array, find the sum from index l to r.
# [2, 4, 6, 8, 10], l=1, r=3 → 18
# arr=[2,4,6,8,10]
# l=1
# r=3
# prefix=[0]*len(arr)
# prefix[0]=arr[0]
# for i in range(1,len(arr)):
#     prefix[i]=prefix[i-1]+arr[i]
#     if l==0:
#         result=prefix[r]
#     else:
#         result=prefix[3]-prefix[0]
# print(result)

# 3.Multiple queries. Given an array and queries [(0,2), (1,4), (2,2)], answer each in O(1).
# [1, 2, 3, 4, 5] → [6, 14, 3]
# arr=[1,2,3,4,5]
# queries=[(0,2),(1,4),(2,2)]
# prefix=[0]*len(arr)
# prefix[0]=arr[0]
# for i in range(1,len(arr)):
#     prefix[i]=prefix[i-1]+arr[i]
# results=[]
# for l,r in queries:
#     if l==0:
#         result=prefix[r]
#     else:
#         result=prefix[r]-prefix[l-1]
#     results.append(result)
# print(results)

# 4.Total sum check. Using only the prefix array, get the sum of the whole array and the sum of the last k elements.
# [5, 2, 7, 1], k=2 → total=15, last 2 = 8
# arr=[5,2,7,1]
# k=2
# n=len(arr)
# prefix=[0]*n
# prefix[0]=arr[0]
# for i in range(1,n):
#     prefix[i]=prefix[i-1]+arr[i]
# total=prefix[n-1]
# left=n-k
# if left==0:
#     last_k=prefix[n-1]
# else:
#     last_k=prefix[n-1]-prefix[left-1]
# print("total=",total)
# print("last",k,"=",last_k)

# Medium
# 5.Equilibrium index. Find an index where the sum on the left equals the sum on the right.
# [1, 3, 5, 2, 2] → 2
# 6.Even-sum ranges. Given queries, count how many return an even sum.
# 7.Count of a value in a range. Build a prefix count array to answer "how many times does x appear between l and r?"
# [1, 2, 1, 3, 1], x=1, l=0, r=3 → 2
# 8.Maximum subarray sum of size k. Use prefix sums to find the largest sum of any k consecutive elements.
# [2, 1, 5, 1, 3, 2], k=3 → 9

# 9.Reverse an array using two pointers.
# [1, 2, 3, 4] → [4, 3, 2, 1]
# arr=[1,2,3,4]
# left=0
# right=len(arr)-1
# while left<right:
#     temp=arr[left]
#     arr[left]=arr[right]
#     arr[right]=temp
#     left+=1
#     right-=1
# print(arr)

# 10.Pair with target (sorted). Return the pair that sums to the target.
# [1, 3, 5, 8, 10], target=13 → (5, 8)
# arr=[1,3,5,8,10]
# target=13
# left=0
# right=len(arr)-1
# found=False
# while left<right:
#     total=arr[left]+arr[right]
#     if total==target:
#         print("(",arr[left],",",arr[right],")")
#         found=True
#         break
#     elif total<target:
#         left+=1
#     else:
#         right-=1
# if found==False:
#     print("not found")

# 11.Palindrome check. Check if an array or string reads the same both ways.
# [1, 2, 3, 2, 1] → True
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
#     print("palindrome")
# else:
#     print("not palindrome")

# 12.Reverse a string using two pointers.
# "hello" → "olleh"
# s="hello"
# arr=[]
# for i in range(len(s)):
#     arr=arr+[s[i]]
# left=0
# right=len(arr)-1
# while left<right:
#     temp=arr[left]
#     arr[left]=arr[right]
#     arr[right]=temp
#     left+=1
#     right-=1
# result=""
# for i in range(len(arr)):
#     result=result+arr[i]
# print(result)

# Medium
# 13.Count pairs with a given sum (sorted).
# [1, 2, 3, 4, 5], target=6 → 2 pairs: (1,5), (2,4)
# 14.Pair with difference. In a sorted array, find a pair whose difference equals k.
# [1, 3, 5, 8], k=5 → (3, 8)
# 15.Squares of a sorted array. The array may contain negatives. Return squares in sorted order.
# [-4, -1, 0, 3, 10] → [0, 1, 9, 16, 100]