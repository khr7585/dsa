# 1.Insert a value at a given index without using insert().
# [1, 2, 4, 5], index=2, value=3 → [1, 2, 3, 4, 5]
arr=[1,2,3,4,5]
position=2
value=3
arr.append(0)
for i in range(len(arr)-1,position,-1):
    arr[i]=arr[i-1]
    print(arr)