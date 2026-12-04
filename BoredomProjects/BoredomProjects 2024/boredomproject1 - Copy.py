print('This was a project made by Hisham for fun. This is not intended for professional use')
print('Soldier512©️ All rights reserved 2024©️')

import math

class Metric():
    def __init__(self):
        pass

    def BMI_M(self, Height_M, Weight_M):
        bmi_m = Height_M * Height_M / Weight_M
        return bmi_m

class Imperial():
    def __init__(self):
        pass

    def BMI_IM(self, Height_IM, Weight_IM):
        bmi_IM = 703 * Height_IM * Height_IM / Weight_IM
        return bmi_IM

run = True
while run:
    y_n_var = input('Do you want to quit this application? y/n: ')
    
    if y_n_var == 'y':
        break
    else:
        pass
    user_input_iorm = input('Hi, Would you like to use Metric system or Imperial system for calculating your BMI? ')
    user_input_iormC = user_input_iorm.upper()

    if user_input_iormC == 'METRIC':
        h_m = float(input('Enter your height in meters: '))
        w_m = float(input('Enter your weight in kg: '))

        metric = Metric()
        bmi_M = metric.BMI_M(h_m, w_m)
        print('Your BMI is:', bmi_M)

    if user_input_iormC == 'IMPERIAL':
        h_IM = float(input('Enter your height in inches: '))
        w_IM = float(input('Enter your weight in pounds (LB): '))

        imperial = Imperial()
        bmi_IM = imperial.BMI_IM(h_IM, w_IM)
        print('Your BMI is:', bmi_IM)