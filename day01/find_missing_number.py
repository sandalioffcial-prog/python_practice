
# query1=why did it say not to use "sum()"? actual_sum-og_sum=missing_number
#query2=why this isn't working without break? the values of lhs are in range but they would no longer match with rhs and thus giving6,7,8..
'''
numbers = [1, 2, 3, 4, 6, 7, 8, 9, 10]
for i in range(1,10):
    if (i != numbers[i-1]): 
        print(i)
        break
'''

numbers = [3, 1, 2, 6, 5, 7, 9, 10, 8]
found_sum=0
for i in numbers:
    found_sum+=i
real_sum=10*(10+1)/2
missing_number=real_sum-found_sum
print(missing_number)