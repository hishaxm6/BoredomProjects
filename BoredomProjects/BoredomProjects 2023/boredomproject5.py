print('This was a project made by Hisham for fun. This is not intended for professional use')
print('Soldier512©️ All rights reserved 2024©️')

# Finding Perimeter and Area

quit_var = input('Do you want to quit? ')
if quit_var == 'y':
    quit()
if quit_var == 'n':
    pass

print('In this Application you can find perimeter of rectangle or square and Area of square or rectangle.')
print('More shapes will be added soon')
print('The options are A and B')
print('A is perimeter and B is area')
print('A1 is the perimeter of rectangle and A2 is perimeter of square')
print('B1 is the area of rectangle and B2 is the area of square')

# Perimeter
class Perimeter():
    def __init__():
        pass

    def rectangle(l, b):
        print(2 * l + b)

    def square(side):
        print(4 * side)

# Area
class Area():
    def __init__():
        pass

    def rectangle(l, b):
        print(l * b)

    def square(side):
        print(side * side)
    
    def rhombus(diagonal1, diagonal2):
        (print(1/2 * diagonal1 * diagonal2))

run = True
while run:
    x = input('What would you like to do? Perimeter or Area? A1 for Perimeter of Rectangle A2 for Area for Rectangle B1 for Perimetetr of Square B2 for Area of Square, B3 for area of rhombus ')

    if x == 'A1':
        l_rect_perim = int(input('Enter length of Rectangle for Perimeter: '))
        b_rect_perim = int(input('Enter breadth of Rectangle for Perimeter: '))
        Perimeter.rectangle(l_rect_perim, b_rect_perim)

    if x == 'A2':
        side_square_perim = int(input('Enter side of Square: '))
        Perimeter.square(side_square_perim)

    if x == 'B1':
        l_rect_area = int(input('Enter length of Rectangle for Area: '))
        b_rect_area = int(input('Enter breadth of Rectangle for Area: '))
        Area.rectangle(l_rect_area, b_rect_area)

    if x == 'B2':
        side_square_area = int(input('Enter side of Square: '))
        Area.square(side_square_area)

    if x == 'B3':
        diagonal1_rhom_area = int(input('Enter Diagonal 1 or 1st diagonal of rhombus: '))
        diagonal2_rhom_area = int(input('Enter Diagonal 2 or 2nd diagonal of rhombus: '))
        Area.rhombus(diagonal1_rhom_area, diagonal2_rhom_area)