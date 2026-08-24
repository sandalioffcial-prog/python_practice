num=27
tries=1
while tries<=3:
    ans=int(input("Enter your guess:"))
    if ans==num:
        print("This is your try",tries,"and you got it correct!!")
        break
    elif ans>num:
        print("This is your try",tries,"and you got it slightly above the true number!!")
    elif ans<num:
        print("This is your try",tries,"and you got it slightly below the true number!!")
    tries+=1