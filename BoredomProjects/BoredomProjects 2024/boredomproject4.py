print('This was a project made by Hisham for fun. This is not intended for professional use')
print('Soldier512©️ All rights reserved 2024©️')

# Calculates Distance travelled, Time taken to travel, Speed, Average Speed, Average Velocity

class Speed():
    def __init__(self):
        pass

    def calculate_speed(self, distance_s, time_s):
        speed = distance_s / time_s
        return speed

class Distance():
    def __init__(self):
        pass
    def calculate_distance(self, speed_d, time_d):
        distance = speed_d * time_d
        return distance

class Time():
    def __init__(self):
        pass
    def calculate_time(self, speed_t, distance_t):
        time = distance_t / speed_t
        return time

class AverageSpeed():
    def __init__(self):
        pass
    
    def average_speed(self, total_time, total_distance):
        av_speed = total_distance / total_time
        return av_speed
    
class AverageVelocity():
    def __init__(self):
        pass
    def average_velocity(self, total_displacement, total_time):
        av_velocity = total_displacement / total_time
        return av_velocity

class Momentum():
    def __init__(self):
        pass

    def momentum(self, mass, velocity):
        momentum = mass * velocity
        return momentum

class Force():
    def __init__(self):
        pass

    def force(self, mass, accelaration):
        force = mass * accelaration
        return force

run = True
while run:

    choice = input('Do you want to quit? y/n: ')

    if choice not in{'y', 'n'}:
        print('invalid choice')
        continue

    if choice == 'y':
        break
    elif choice == 'n':
        pass

    print('What do you want to calculate?')
    print('1. Calculate the speed (with time taken to travel and distance travelled)')
    print('2. Calculate the distance travelled (with speed and time taken to travel)')
    print('3. Calculate the time taken to travel (with distance travelled and speed)')
    print('4. Calculate average speed (with total distance travelled and total time taken to travel)')
    print('5. Calculate average velocity (with total displacemnt and total time)')
    print('6. Calculate momentum (with mass and velocity)')
    print('7. Calculate Force (with mass and accelaration)')

    choice_function = int(input('What do you want to calculate? (1, 2, 3, 4, 5, 6, 7): '))

    if choice_function not in{1, 2, 3, 4, 5, 6, 7}:
        print('invalid choice')
        continue

    if choice_function == 1:
        print('Calculating speed')
        s_d = float(input('Enter distance travelled (kilometers): '))
        s_t = float(input('Enter time taken to travel (hours): '))

        speed_v = Speed()
        speed = speed_v.calculate_speed(s_d, s_t)
        print('Speed is:', speed, 'km/h')
    
    elif choice_function == 2:
        print('Calculating distance travelled')
        d_s = float(input('Enter speed (kilometers/hour): '))
        d_t = float(input('Enter time taken to travel (hours): '))

        distance_v = Distance()
        distance = distance_v.calculate_distance(d_s, d_t)
        print('Distance travelled is: ',distance, 'kilometer')

    elif choice_function == 3:
        print('Calculating time taken to travel')
        t_s = float(input('Enter speed (km/h): '))
        t_d = float(input('Enter distance travelled (kilometers): '))

        time_v = Time()
        time = time_v.calculate_time(t_s, t_d)
        print('Time taken to travel is:', time, 'Hours')
    
    elif choice_function == 4:
        print('Calculating average speed')
        avs_tt = float(input('Enter total time taken to travel (in minutes): '))
        avs_td = float(input('Enter total distance travelled (in meters): '))

        avs_v = AverageSpeed()
        avs = avs_v.average_speed(avs_tt, avs_td)
        print('Average speed is: ', avs, 'km/h')
    
    elif choice_function == 5:
        print('Calculating average velocity')
        avv_td = float(input('Enter the total displacement of the object/body (in meters) : '))
        avv_tt = float(input('Enter total time (in minutes) : '))

        avv_v = AverageVelocity()
        avv = avv_v.average_velocity(avv_td, avv_tt)
        print('Average Velocity is: ', avv, 'meters')
    
    elif choice_function == 6:
        print('Calculating Momentum')
        m_mass = float(input('Enter the mass of the object (in KG, kilograms): '))
        m_velocity = float(input('Enter velocity of the object (in m/s, meter per second): '))

        m_m = Momentum()
        m = m_m.momentum(m_mass, m_velocity)
        print('Momentum is: ', m, 'meter/second')
    
    elif choice_function == 7:
        print('Calculating Force')
        f_mass = float(input('Enter the mass of the object (in KG, kilograms): '))
        f_accelaration = float(input('Enter the accelaration of the object (in m/s², meter per second²)'))

        f_force = Force()
        f = f_force.force(f_mass, f_accelaration)
        print('Force is: ', f, 'Newton')