sentence = "python is easy and python is powerful"
freq={}
words=sentence.split()
for i in words:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1
print(freq)