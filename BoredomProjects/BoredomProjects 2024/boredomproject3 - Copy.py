print('This was a project made by Hisham for fun. This is not intended for professional use')
print('Soldier512©️ All rights reserved 2024©️')

# Converting hectare to meter² and vice versa

class conversion():
    def __init__(self):
        pass

    def hectare_to_meter_sq(self, hectare):
        meter_sq = hectare * 10000
        return meter_sq

    def meter_sq_to_hectare(self, meter_sq):
        hectare = meter_sq / 10000
        return hectare

run = True
while run:
    convert = conversion()
    y_n_var = input('Do you want to quit? y/n: ')

    if y_n_var == 'y':
        break
    if y_n_var == 'n':
        pass

    choice = input('Do you want to convert 1.hectare to meter² or 2.meter² to hectare? 1. or 2.? : ')

    if choice not in {'1', '2'}:
        print('invalid choice')
        continue

    if choice == '1':
        hectare = float(input('Enter hectare: '))
        meter_sq = convert.hectare_to_meter_sq(hectare)
        print(meter_sq)
        
    if choice == '2':
        meter_sq = float(input('Enter m²: '))
        hectare = convert.meter_sq_to_hectare(meter_sq)
        print(hectare)
