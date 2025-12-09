import random

class Guess:
    def play(self):
        print('Welcome to Rock-Paper-Scissors Game...')
        print('Choose any one of the options:')
        print('1. Rock')
        print('2. Paper')
        print('3. Scissors')
        print('0. Exit the Game')

        while True:
            user_choice = int(input('Enter your Choice: '))
            choices = ['Rock', 'Paper', 'Scissors']
            laptop_choice = random.choice(choices)

            if user_choice == 0:
                print('Chala ja .....')
                break
            
            elif user_choice == 1:
                print('Your choice is Rock', laptop_choice)
                
            elif user_choice == 2:
                print('Your choice is Paper', laptop_choice)
                
            elif user_choice == 3:
                print('Your choice is Scissors', laptop_choice)
                
            else:
                print('Andha hai kya ....., Input Thik se Dal Na')
                continue

            if (user_choice == 1 and laptop_choice == "Scissors") or \
               (user_choice == 2 and laptop_choice == "Rock") or \
               (user_choice == 3 and laptop_choice == "Paper"):
                print("Winner Winner, Chicken Dinner!")
                
            elif (user_choice == 1 and laptop_choice == "Paper") or \
                 (user_choice == 2 and laptop_choice == "Scissors") or \
                 (user_choice == 3 and laptop_choice == "Rock"):
                print("L lag gaye bhai!")

            else:
                print("Bara Bari ka Mukabla Tha Bidu.....")

game = Guess()
game.play()
