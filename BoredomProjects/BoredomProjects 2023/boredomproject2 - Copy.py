# Application developed by Hisham
print('This was a project made by Hisham for fun. This is not intended for professional use')
print('Soldier512©️ All rights reserved 2024©️')
# Creates a txt file and writes whatever you wrote here
print('Application Developed by Hisham')
import os
FILE_NAME = 'data.txt'

def write(inpt):
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode='a', newline='') as file:
            file.write(inpt)

def read():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode='r') as file:
            lines = file.readlines()
            for line in lines:
                print(line) 

def main():
    while True:
        print('Welcome, select one option:')
        print('1. Write data to text file')
        print('2. Read data from text file')
        print('3. Quit program')
        
        choice = int(input('Enter your choice: '))

        if choice == 1:
            choice1 = input('Enter the data: ')
            write(choice1)
        if choice == 2:
            read()
        if choice == 3:
            break

main()