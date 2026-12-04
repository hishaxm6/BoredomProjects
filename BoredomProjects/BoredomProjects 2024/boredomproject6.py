print('This was a project made by Hisham for fun. This is not intended for professional use')
print('Soldier512©️ All rights reserved 2024©️')

# KG - LBS, LBS - KG
# KG - TON, TON - KG
# LBS- TON, TON - LBS

class conversion():
    def __init__(self):
        pass

    def kg_to_lbs(self, kilo):
        pounds = kilo * 2.205
        return pounds
    
    def lbs_to_kg(self, lbs):
        kilogram = lbs / 2.205
        return kilogram
    
    def kg_to_ton(self, kg):
        ton = kg / 907.2
        return ton
    
    def ton_to_kg(self, ton):
        kilog = ton * 907.2
        return kilog
    
    def lbs_to_ton(self, lbs):
        tonp = lbs / 2000
        return tonp
    
    def ton_to_lbs(self, ton):
        pound = ton * 2000


run = True
while run:
    convert = conversion()

    y_n_var = input('Do you want to quit? (y/n): ')

    if y_n_var == 'y':
        break
    elif y_n_var == 'n':
        pass

    print('Here are the choices:')
    print('1. KG TO POUNDS')
    print('2. POUNDS TO KG')
    print('3. KG TO TON')
    print('4. TON TO KG')
    print('5. POUNDS TO TON')
    print('6. TON TO POUNDS')

    choice = input('Enter your choice: ')

    if choice not in{'1', '2', '3', '4', '5', '6'}:
        print('Invalid choice')
        continue

    if choice == '1':
        print('Converting KG to Pounds')
        kilogram_1 = float(input('Enter KG to convert to Pounds: '))
        pounds_1 = convert.kg_to_lbs(kilogram_1)
        print(pounds_1)

    if choice == '2':
        print('Converting Pounds to KG')
        pounds_2 = float(input('Enter Pounds to convert into KG: '))
        kilogram_2 = convert.lbs_to_kg(pounds_2)
        print(kilogram_2)

    if choice == '3':
        print('Converting KG to TON (US)')
        kilogram_3 = float(input('Enter KG to convert into TON: '))
        TON_1 = convert.kg_to_ton(kilogram_3)
        print(TON_1)

    if choice == '4':
        print('Converting TON to KG')
        TON_2 = float(input('Enter TON to convert into KG: '))
        kilogram_4 = convert.ton_to_kg(TON_2)
        print(kilogram_4)

    if choice == '5':
        print('Converting Pounds to TON')
        pounds_3 = float(input('Enter Pound to covnert into TON: '))
        TON_3 = convert.lbs_to_ton(pounds_3)
        print(TON_3)

    if choice == '6':
        print('Converting TON to Pounds')
        TON_4 = float(input('Enter TON to convert into Pounds: '))
        pounds_4 = convert.ton_to_lbs(TON_4)
        print(pounds_4)
