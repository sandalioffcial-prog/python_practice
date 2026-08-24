students = {
    "A": 78,
    "B": 92,
    "C": 65,
    "D": 88,
    "E": 91
}
maxx=0
avg=0
low=101
highest=""
ab80=0
total=0
for i,j in students.items():
    
    if j > maxx:
        maxx=j
        highest=i
    elif j<low:
        low=j
    if j>80:
        ab80+=1
    total+=j
avg=total/len(students)

print("HIGHEST SCORER IS:",maxx)
print("LOWEST SCORER IS:",low)
print("AVERAGE TOTAL IS:",avg)
print("Students above 80 are:",ab80)