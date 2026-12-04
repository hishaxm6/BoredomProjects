print('This was a project made by Hisham for fun. This is not intended for professional use')
print('Soldier512©️ All rights reserved 2024©️')

# Application related to weight and mass

class weight_clac():
    def __init__(self):
        pass

    def weight(self, mass, grav_cons):
        weiht = mass * grav_cons
        return weiht

class mass_clac():
    def __init__(self):
        pass

    def mass(self, weght, grav_conc):
        mss = weght / grav_conc
        return mss

class weight_in_moon_class():
    def __init__(self):
        pass
    
    def wegt_in_moon(self, weight_earth):
        w_t_inmoon = weight_earth / 6
        return w_t_inmoon

run = True
while run:

    choice = input('Do you want to quit? (y/n): ')

    if choice not in{'y', 'n'}:
        print('invalid choice')
        continue
    elif choice == 'y':
        break
    elif choice == 'n':
        pass
    
    
    print('To calculate weight, type 1')
    print('To calculate mass press 2')
    print('To calculate weight in moon press 3')

    usr_input = int(input('What would you like to calculate?: '))

    if usr_input == 1:
        weight = weight_clac()
        m_ss = float(input('Enter the mass of the object: '))
        grav_cons = float(input('Enter the gravitation constant of the planet (eg: earth\'s gravitational constant is 9.8): '))
        wegh = weight.weight(m_ss, grav_cons)
        print('Weight of the object is: ', wegh, 'Newtons')
    
    if usr_input == 2:
        mass = mass_clac()
        weght = float(input('Enter the weight of the object: '))
        grav_cons_2 = float(input('Enter the gravitation constant of the planet (eg: earth\'s gravitational constant is 9.8): '))
        m_ss_2 = mass.mass(weght, grav_cons_2)
        print('Mass of the object is: ', m_ss_2, 'Kilograms')