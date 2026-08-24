numbers = [12, 45, 7, 89, 23, 89, 56, 34]
maxx=0
smaxx=0
for i in numbers:
    if i>maxx:
        maxx=i
    if i<maxx and i>smaxx:
        smaxx=i
print(smaxx)