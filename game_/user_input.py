def get_user_choice():
    try:
        user = int(input("\nChoose:\n0 = Rock\n1 = Paper\n2 = Scissors\n(-1 to exit)\nEnter choice: "))
        return user
    except:
        return -2