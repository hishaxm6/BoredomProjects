print('This was a project made by Hisham for fun. This is not intended for professional use')
print('Soldier512©️ All rights reserved 2024©️')

'''
To convert Degrees Celsius or centigrade to degrees fahrenheit:
Multiply by 9 divide by 5 and add 32
for example:
convert 10 degree celsius to fahrenheit
10(9 / 5 + 32)

To convert degrees fahrenheit to degrees celcius or centigrade:
Subtract 32 , multiply by 5 then divide by 9
for example:
convert 10 degree fahrenheit to celsius 
10 - 32 * 5 / 9
'''
quit_var = input('Do you want to quit? y/n: ')
if quit_var == 'y':
    quit()
else:
    pass

print('This application converts degree celsius to degree fahrenheit or degree fahrenheit to degree celsius')
print('1 for celsius to fahrenheit')
print('2 for fahrenheit to celsius')
print('3 for celsius to kelvin')
print('4 for kelvin to celsius')


class Conversion():
    def __init__(self):
        pass
    def celsius_to_fahrenheit(temp_celsius):
        print(int(temp_celsius * 9 / 5 + 32))

    def fahrenheit_to_celsius(temp_fahrenheit):
        print(int((temp_fahrenheit - 32) * 5 / 9))
    
    def celsius_to_kelvin(temp_celsius_k):
        print(int(temp_celsius_k + 273))

    def kelvin_to_celsius(temp_kelvin):
        print(int(temp_kelvin - 273)) 


run = True
while run:
    x = int(input('What would you like to convert? (celsius to fahrenheit or fahrenheit to celsius): '))

    if x == 1:
        temperature_conversion_to_fahrenheit = int(input('Enter Celsius to convert into Fahrenheit: '))
        Conversion.celsius_to_fahrenheit(temperature_conversion_to_fahrenheit)

    elif x == 2:
        temperature_conversion_to_celsius = int(input('Enter Fahrenheit to convert into Celsius: '))
        Conversion.fahrenheit_to_celsius(temperature_conversion_to_celsius)
    
    elif x == 3:
        temprature_conversion_to_kelvin = int(input('Enter celsius to convert into kelvin: '))
        Conversion.celsius_to_kelvin(temprature_conversion_to_kelvin)
    
    elif x == 4:
        temprature_conversion_to_celsius_k = int(input('Enter kelvin to convert into celsius: '))
        Conversion.kelvin_to_celsius(temprature_conversion_to_celsius_k)