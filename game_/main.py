from user_input import get_user_choice
from computer import get_computer_choice
from display import show_choices
from logic import decide_winner

def play_game():
    print("Rock Paper Scissors Game")

    while True:
        user = get_user_choice()

        if user == -1:
            print("Game Over")
            break

        if user not in [0, 1, 2]:
            print("Invalid choice")
            continue

        comp = get_computer_choice()
        show_choices(user, comp)
        decide_winner(user, comp)

play_game()