from utils import emojis

def show_choices(user, comp):
    print("\nComputer chose:", emojis[comp])
    print("You chose:", emojis[user])