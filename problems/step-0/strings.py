#22.REVERSE A STRING
name="hemanth"
store=""
for i in range(len(name)-1,-1,-1):
    store=store+name[i]
print(store)

#23.CHECK WHETHER A STRING IS A PALINDROME
name="wows"
store=""
for i in range(len(name)-1,-1,-1):
    store=store+name[i]
if name==store:
    print("it is a palindrome")
else:
    print("it is not a palindrome")
    
#24.COUNT VOWELS IN A STRING
name="hemanth"
vowels=0
for i in name:
    if i in "aeiouAEIOU":
        vowels=vowels+1
print(vowels)