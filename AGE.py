age=int(input("ENTER YOUR AGE: "))

if age <= 21:
    print("YOU ARE TOO BIG FOR THE TOURNAMENT.")

    if age == 20:
        print("YOU GOT SELECTED ON THE MARK.")

    elif age <= 15:
        print('YOU ARE IN THE PERFECT AGE.')

    elif age <= 10:
        print("YOUNG CHAMP! YOU ARE SELECTED FOR THE TOURNAMENT!!")

else:
    print("TOO SMALL")
    