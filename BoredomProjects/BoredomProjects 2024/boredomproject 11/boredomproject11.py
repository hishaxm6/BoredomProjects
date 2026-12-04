import os
import csv

FILE_NAME = 'database.csv'

if not os.path.exists:
    with open(FILE_NAME, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Name', 'Class', 'Section'])

def add_students():
    name = input('Enter the name of the student: ')
    class1 = input('Enter the class of the student: ')
    section = input('Enter the section of the student: ')
    with open(FILE_NAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([name, class1, section])
    print('The Student was entered sucessfully')

def view_students():
    try:
        with open(FILE_NAME, mode='r') as file:
            reader = csv.reader(file)
            print(f"{'Name':<20}{'Class':<10}{'Section':<10}")
            print("-" * 40)
            for row in reader:
                if row:
                    print(f"{row[0]:<20}{row[1]:<10}{row[2]:<10}")
    except FileNotFoundError:
        print('No data found. This file does not exist')

def delete_students():
    name = input('Enter the name of the student which you would like to delete: ')
    rows = []
    found = False
    with open(FILE_NAME, mode='r') as file:
        reader = csv.reader(file)
        for row in reader:
            if row and row[0] != name:
                rows.append(row)
            elif row and row[0] == name:
                found = True
    if found:
        with open(FILE_NAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(rows)
        print(f"Student '{name}' was deleted succesfully")
    else:
        print(f"Student '{name}' was not found")

def menu():
    while True:
        print('Student Management System (SMS)')
        print('1. Add students')
        print('2. Delete students')
        print('3. View students')
        print('4. Close this program')
    
        choice = int(input('Enter your choice: '))

        if choice == 1:
            add_students()
        elif choice == 2:
            delete_students()
        elif choice == 3:
           view_students()
        elif choice == 4:
            print('Exiting program goodbye!')
            break
        else:
            print('Invalid choice')

menu()