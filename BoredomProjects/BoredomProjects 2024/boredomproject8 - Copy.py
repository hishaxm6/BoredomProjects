print('This was a project made by Hisham for fun. This is not intended for professional use')
print('Soldier512©️ All rights reserved 2024©️')

# Calculates Concentration of the solution
# Using mass/mass, mass/volume, volume/volume (of solute and solution)

class MassByMass:
    def __init__(self):
        pass

    def MassByMass(self, mass_solute, mass_solution):
        m_s = mass_solute
        m_sol = mass_solution
        concentration_m_by_m = m_s / m_sol * 100


class VolumeByVolume:
    def __init__(self):
        pass

    def VolumeByVolume(self, volume_s, volume_sol):
        vol_s = volume_s
        vol_sol = volume_sol
        concentration_vol_by_vol = vol_s / vol_sol * 100

run = True
while run:
    
    y_n_var = input('Do you want to quit? (y/n): ')

    if y_n_var == 'y':
        run = False
    elif y_n_var == 'n':
        pass

    print(' 1 for Mass By Mass % ')
    print(' 2 for Volume By Volume % ')
    concentration = input('How would you like to calculate the concentration of solution?: ')

    if concentration == '1':
        mass_s = int(input('Enter the mass of solute (grams): '))
        mass_sol = int(input('Enter mass of solution (solute + solution) (grams): '))
        mass_mass = MassByMass()
        concentration_m_m = mass_mass.MassByMass(mass_s, mass_sol)
        print('Concentration of solution: ',concentration_m_m, '%')
    elif concentration == '2':
        vol_s = int(input('Enter the volume of solute: '))
        