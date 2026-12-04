# Application developed by Hisham
print('This was a project made by Hisham for fun. This is not intended for professional use')
print('Soldier512©️ All rights reserved 2024©️')
'''
Check if LHS = RHS
User will give 2 set of numbers and will check if LHS = RHS in addition, multiplication, subtraction, division.
1 set has 2 numbers
'''
print('Hello!')
print('Just enter the numbers and it will show you if it is LHS = RHS')
print('!= means, LHS not equal to RHS')

user_input1_first = int(input('Enter first number for 1st input: '))
user_input1_second = int(input('Enter second number for 1st input: '))

user_input2_first = int(input('Enter first number for 2nd input: '))
user_input2_second = int(input('Enter second number for 2nd input: '))

LHS_RHS_addition_1st_input = user_input1_first + user_input1_second
LHS_RHS_addition_2nd_input = user_input2_first + user_input2_second

LHS_RHS_subtraction_1st_input = user_input1_first - user_input1_second
LHS_RHS_subtraction_2nd_input = user_input2_first - user_input2_second

LHS_RHS_multiplication_1st_input = user_input1_first * user_input1_second
LHS_RHS_multiplication_2nd_input = user_input2_first * user_input2_second

LHS_RHS_division_1st_input = user_input1_first / user_input1_second
LHS_RHS_division_2nd_input = user_input2_first / user_input2_second

if LHS_RHS_addition_1st_input == LHS_RHS_addition_2nd_input:
    print('Addition: LHS = RHS')
else:
    print('Addition: LHS != RHS')
if LHS_RHS_subtraction_1st_input == LHS_RHS_subtraction_2nd_input:
    print('Subtraction: LHS = RHS')
else:
    print('Subtraction: LHS != RHS')
if LHS_RHS_multiplication_1st_input == LHS_RHS_multiplication_2nd_input:
    print('Multiplication: LHS = RHS')
else:
    print('Multiplication: LHS != RHS')
if LHS_RHS_division_1st_input == LHS_RHS_division_2nd_input:
    print('Division: LHS = RHS')
else:
    print('Division: LHS != RHS')