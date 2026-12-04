print('This was a project made by Hisham for fun. This is not intended for professional use')
print('Soldier512©️ All rights reserved 2024©️')

# Calculate the perimeter and area of triangle

class Perimeter():
    def __init__(self):
        pass
    
    def perimeter_triangle(self, side_a, side_b, side_c):
        perimeter = side_a + side_b + side_c
        return perimeter

class Area():
    def __init__(self):
        pass
    
    def area_triangle(self, base, height):
        area_reg = 1/2 * base * height
        return area_reg

run = True
while run:

    y_n_var = input('Do you want to quit? (y/n): ')
    if y_n_var == 'y':
        break
    else:
        pass

    if y_n_var not in {'y', 'n'}:
        print('invalid choice')
        continue

    print('What would you like to do?')
    print('1. Calculate the Perimeter of triangle')
    print('2. Calculate the area of triangle using heron formula')
    print('3. Calculate area of triangle using 1/2 * base * height formula')

    choice_function = int(input('What would you like to do?(1, 2, 3): '))

    if choice_function == 1:
        print('Calculating Perimeter')

        s_a = float(input('Enter First side of triangle (in centimeters): '))
        s_b = float(input('Enter Second side of triangle (in centimeters): '))
        s_c = float(input('Enter Third side of triangle (in centimeters): '))

        perimeter = Perimeter()
        perimeter_triangle = perimeter.perimeter_triangle(s_a, s_b, s_c)
        
        print('The perimeter is: ', perimeter_triangle, 'cm')
    
    elif choice_function == 2:
        print('Calculating Area')

        base_triangle = float(input('Enter base of triangle (in centimeters): '))
        height_triangle = float(input('Enter height of triangle (in centimeters): '))

        area = Area()
        area_triangle = area.area_triangle(base_triangle, height_triangle)

        print('The area is: ', area_triangle, 'cm²')