#20.COUNT THE FREQUENCY OF ELEMENTS IN A LIST
numbers=[1,2,3,1,2,3,1,2,3]
frequency={}
for num in numbers:
    if num in frequency:
        frequency[num]=frequency[num]+1
    else:
        frequency[num]=1
print(frequency)

#21.STORE STUDENT DETAILS (NAME,AGE,MARKS) AND PRINT THEM
details=[
    {
        "name":"hemanth",
        "age":22,
        "marks":897
    }
]
print(details)