l=[10,22,33,44,55,66,77]
size=len(l)
even=0
odd=0
for i in range(0,size):
    if l[i]%2==0:
        even+=1
    else:
        odd+=1
print("Number of even is",even,"and Number of odd is",odd)