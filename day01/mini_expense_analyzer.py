expenses = [
    ("Food", 250),
    ("Travel", 500),
    ("Food", 150),
    ("Shopping", 1200),
    ("Travel", 300),
    ("Food", 200)
]
expenditure=0
foodexp=0
travelexp=0
shopexp=0
maxx=0
high=""
for i in range(0,len(expenses)):
    expenditure+=expenses[i][1]
    if "Food" in expenses[i][0]:
        foodexp+=expenses[i][1]
    if "Travel" in expenses[i][0]:
        travelexp+=expenses[i][1]
    if "Shopping" in expenses[i][0]:
        shopexp+=expenses[i][1]
if foodexp>travelexp and foodexp>shopexp:
    high="Food"
elif travelexp>foodexp and travelexp>shopexp:
    high="Travel"
elif shopexp>travelexp and shopexp>foodexp:
    high="Shopping"

print("Total expenditure:",expenditure)
print("Total spent on Food-",foodexp)
print("Total spent on Travel-",travelexp)
print("Total spent on Shopping-",shopexp)
print("Category with the highest expenditure is",high)

    