#step-0
#25.READ A FILE AND COUNT THE NUMBER OF WORDS
with open("../dsa.txt","r") as file:
    content=file.read()
words=content.split()
count=len(words)
print(count)