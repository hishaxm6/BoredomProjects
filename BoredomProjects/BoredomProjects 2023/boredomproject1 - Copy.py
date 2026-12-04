# Application developed by Hisham

print('This was a project made by Hisham for fun. This is not intended for professional use')
print('Soldier512©️ All rights reserved 2024©️')

quit_var = input("Do you want to quit? y/n ")
if quit_var == "y":
    quit()
if quit_var == "n":
    pass

operations = print("0 for addition, 1 for subtraction, 2 for division, 3 for multiplication, 4 for percentage, 5 for floor division ")
x = int(input("Enter first Number(a) "))
y = int(input("Enter second Number(b) "))
z = input("What operation would you like to perform? ")


class Math():
    def __init__(self):
        pass
    def addition(a, b):
        print(a + b)
        print(b + a)
        print(a + a)
        print(b + b)
    def subtraction(a, b):
        print(a - b)
        print(b - a)
        print(a - a)
        print(b - b)
    def division(a, b):
        print(a / b)
        print(b / a)
        print(a / a)
        print(b / b)
    def multiplication(a, b):
        print(a * b)
        print(b * a)
        print(a * a)
        print(b * b)
    def percentage(a, b):
        print(a % b)
        print(b % a)
        print(a % a)
        print(b % b)
    def floor_division(a, b):
        print(a // b)
        print(b // a)
        print(a // a)
        print(b // b)

Math()

if z == "0":
    Math.addition(x, y)
elif z == "1":
    Math.subtraction(x, y)
elif z == "2":
    Math.division(x, y)
elif z == "3":
    Math.multiplication(x, y)
elif z == "4":
    Math.percentage(x, y)
elif z == "5":
    Math.floor_division(x, y)