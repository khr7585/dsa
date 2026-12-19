# 1.sliding window-is a technique used to solve problems involving continuous elements(subarrays) in an array
# arr=[2,4,1,7,3,6]
# Suppose we need to find the maximum sum of 3 consecutive elements
# [2, 4, 1] = 7
# [4, 1, 7] = 12
# [1, 7, 3] = 11
# [7, 3, 6] = 16
# output=16

# Why use Sliding Window?
# Without sliding window, we repeatedly calculate sums.
# With sliding window, we remove the previous element and add the next element.
# This reduces time complexity from O(n × k) to O(n).

# 2.fixed size sliding window-when the window size(k) is already given and remains constant, it is called fixed-size sliding window
# example:O(n) and space-O(1)
# arr=[2,4,1,7,3,6]
# k=3
# window_sum=0
# for i in range(k):
#     window_sum+=arr[i]
# max_sum=window_sum
# for i in range(k,len(arr)):
#     window_sum=window_sum-arr[i-k]+arr[i]
#     if window_sum>max_sum:
#         max_sum=window_sum
# print(max_sum)

# 3.variable-size sliding window-when the window size is not fixed and changes depending on a condition,it is called variable-size sliding window
# Usually, we use two pointers:
# - left – Starting position of the window.
# - right – Ending position of the window.
# example:Find the smallest subarray whose sum is greater than or equal to 7
# time-O(n) and space-O(1)
# arr=[2,3,1,2,4,3]
# target=7
# left=0
# current_sum=0
# min_length=len(arr)+1
# for right in range(len(arr)):
#     current_sum+=arr[right]
#     while current_sum>=target:
#         length=right-left+1
#         if length<min_length:
#             min_length=length
#         current_sum-=arr[left]
#         left+=1
# if min_length==len(arr)+1:
#     print(0)
# else:
#     print(min_length)

# 4.maximum subarray sum-kadne's algorithm-Kadane's Algorithm finds the maximum sum of a continuous subarray.
# It works with positive numbers, negative numbers and mixed numbers.
# time-O(n) and space-O(1)
# arr=[-2,1,-3,4,-1,2,1,-5,4]
# current_sum=arr[0]
# max_sum=arr[0]
# for i in range(1,len(arr)):
#     if current_sum+arr[i]>arr[i]:
#         current_sum=current_sum+arr[i]
#     else:
#         current_sum=arr[i]
#     if current_sum>max_sum:
#         max_sum=current_sum
# print(max_sum)