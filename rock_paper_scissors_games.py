import random
emojis= {'r' : '🪨', 'p' : '📃', 's' : '✂️' }
game = ['r','p','s']
user = 0
robo = 0

user_choice = input('Choose Rock, Paper, Scissors (r/p/s): ').lower()
robo_choice = random.choice(game)

if user_choice == robo_choice:
    print('Tie!')
elif user_choice == 'r' and  robo_choice == 's' or user_choice == 's' and  robo_choice == 'p' or user_choice == 'p' and  robo_choice == 'r':
    print('you won this game')
else:
    print('you lose')

# try:
#     while True:
#
#         if user_choice not in game:
#             print('Invalid choice')
#         elif user_choice == robo_choice and user_choice in game:
#             print('You won')
#             user += 1
#         elif user_choice in game and user_choice == robo_choice.lower:
#             print('You lose')
#             robo += 1
#         print(f"The count is {user}: {robo}")
#         asking = input('Do you want play again (y/n) ').lower()
# except ValueError:
#     print('Please enter a valid string')
