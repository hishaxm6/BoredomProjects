print('This was a project made by Hisham for fun. This is not intended for professional use')
print('Soldier512©️ All rights reserved 2024©️')

# Calculate the density of an object using mass and volume

print('Hello! This application will calculate the density of an object')
print('SI unit mass: KG, volume: cubic metres, density: kilograms per cubic meter')
print('CGS unit mass: grams, volume: cubic centimeters, density: grams per cubic centimeter')
print('Imperial unit mass')

class SI_units():
    def __init__(self):
        pass

    def density(self, mass_SI, volume_SI):
        density_SI = mass_SI / volume_SI
        return density_SI
    
class CGS_units():
    def __init__(self):
        pass

    def density(self, mass_CGS, volume_CGS):
        density_CGS = mass_CGS / volume_CGS
        return density_CGS

class Imperial_units():
    def __init__(self):
        pass
    
    def density(self, mass_IM, volume_IM):
        volume_IM_m = volume_IM * 0.000016387064
        density_IM = mass_IM / volume_IM
        return density_IM

run = True
while run:

    quit_var = input('Do you want to quit this application? y/n: ')

    if quit_var == 'y':
        break
    else:
        pass

    user_input_unit = input('What unit would you like to use? Imperial, CGS or SI?: ')
    user_input_unitC = user_input_unit.upper()

    if user_input_unitC == 'SI':
        m_SI = float(input('Enter Mass in Kilograms (kg): '))
        v_SI = float(input('Enter Volume in cubic meters: '))

        SI = SI_units()
        density_SI = SI.density(m_SI, v_SI)
        print('The density is: ', density_SI, 'kg/m³')
    
    if user_input_unitC == 'CGS':
        m_CGS = float(input('Enter Mass in grams: '))
        v_CGS = float(input('Enter Volume in cubic centimeters: '))

        CGS = CGS_units()
        density_CGS = CGS.density(m_CGS, v_CGS)
        print('The density is: ', density_CGS, 'g/cm³')
    
    if user_input_unitC == 'IMPERIAL':
        m_IM = float(input('Enter Mass in Pounds: '))
        v_IM = float(input('Enter Volume in cubic inches: '))

        IMP = Imperial_units()
        density_IMP = IMP.density(m_IM, v_IM)
        print('The density is: ', density_IMP, 'lbs/in³')