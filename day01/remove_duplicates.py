numbers= [2,5,2,8,5,9,1,8,3]
new=[]
for i in numbers:
    if numbers.count(i)==1:
        new.append(i)
print(new)


