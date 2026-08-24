num=12345
temp=num
result=0
digit=0
while temp>0:
    digit=temp%10
    result=digit+result*10
    temp=temp//10

print(result)