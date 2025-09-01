para=''' I live in Bengaluru.
        The city is famous for its gardens.
        It is the largest city in Karnataka.
    '''
wordCount=len(para.split())
print("Total number of words: ",wordCount)
counts=dict()
words=para.split()
for word in words:
    if word in counts:
        counts[word]=counts[word]+1
    else:
        counts[word]=1
print(counts)
searchWord=input("Enter the search word(case sensitive):")
result=para.find(searchWord)
if result!=-1:
    print(searchWord," found in entered paragraph")
else:
    print(searchWord," not found in paragraph")
