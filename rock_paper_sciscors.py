import random

win = 0
lose = 0
total_games = 0

while True:
    user = int(input('Choose (Rock(0), Paper(1), Scissors(2)): '))
    R_P_C = ['rock', 'paper', 'scissors']
    computer_choice = random.randint(0, 2)

    if user == 0:
        if computer_choice == 1:
            print('\nYou lose\n')
            lose += 1
        elif computer_choice == 2:
            print('\nYou win\n')
            win += 1
        else:
            print('\nTie\n')
        total_games += 1

    elif user == 1:
        if computer_choice == 0:
            print('\nYou win\n')
            win += 1
        elif computer_choice == 2:
            print('\nYou lose\n')
            lose += 1
        else:
            print('\nTie\n')
        total_games += 1

    elif user == 2:
        if computer_choice == 0:
            print('\nYou lose\n')
            lose += 1
        elif computer_choice == 1:
            print('\nYou win\n')
            win += 1
        else:
            print('\nTie\n')
        total_games += 1
    else:
       print('\nplease enter a correct number\n')
    play_again = input('Do you want to play again? (yes/no): ')
    if play_again.lower() == 'no':
      win_percentage = (win / total_games) * 100
      lose_percentage = (lose / total_games) * 100
      print('\nTotal games played:',total_games)
      print('\nFinal win percentage:',win_percentage,'%')
      print('\nFinal lose percentage:',lose_percentage,'%')
      break
    elif play_again.lower() == 'yes':
      print(' ')
    else:
      print('\nPlease enter a correct answer\n')

