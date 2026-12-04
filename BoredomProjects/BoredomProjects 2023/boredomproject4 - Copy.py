print('This was a project made by Hisham for fun. This is not intended for professional use')
print('Soldier512©️ All rights reserved 2024©️')

# Application developed by Hisham

import random

print('Number guessing game')
print('You will have to guess the number')
print('if it matches with the number the computer guessed then you win otherwise you lose')
guess_number = 5
user_input = int(input('Enter any number from 0-10: '))
print(guess_number)

if user_input == guess_number:
    print('YOU WON!!! :)')
if user_input + 1 == guess_number:
    print('You were soo close')
if user_input - 1 == guess_number:
    print('You were soo close')
else:
    print('You Lost :(')