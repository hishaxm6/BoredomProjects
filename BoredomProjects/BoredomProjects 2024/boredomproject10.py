print('This was a project made by Hisham for fun. This is not intended for professional use')
print('Soldier512©️ All rights reserved 2024©️')

# This application calculates weight of an object with its mass and the accelaration due to gravity

class Weight():
    def __init__(self):
        pass
    
    def weight_calc(self, mass, grav_acc):
        weight = mass * grav_acc
        return weight

run = True
while run:

    choice = input('Do you want to quit? (y/n): ')

    if choice == 'y':
        break
    else:
        pass

    print('Calculating Weight...')

    weight = Weight()
    mass = float(input('Enter the mass of the object: '))
    acc_grav = float(input('Enter the accelaration due to gravity: '))
    weight_2 = weight.weight_calc(mass, acc_grav)
    print('Weight of the object is, ', weight_2, 'Newton')