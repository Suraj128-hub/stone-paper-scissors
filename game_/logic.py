def decide_winner(user, comp):
    if user == comp:
        print("Draw")
    elif (user == 0 and comp == 2) or \
         (user == 1 and comp == 0) or \
         (user == 2 and comp == 1):
        print("You Win")
    else:
        print("You Lose")