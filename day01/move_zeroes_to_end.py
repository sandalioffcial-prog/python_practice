numbers = [0, 1, 0, 3, 12, 0, 5]
count=0
for i in numbers:
    if i==0:
        numbers.remove(i)
        count+=1
while count!=0:
    numbers.append(0)
    count-=1
print(numbers)