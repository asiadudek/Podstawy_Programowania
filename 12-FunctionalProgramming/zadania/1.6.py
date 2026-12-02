#Napisz program, który oblicza średnią prędkość pojazdu. 

distance = float(input("Enter distance: "))
hours = int(input("Enter hours: "))
minutes = int(input("Enter minutes: "))

avg_speed = lambda distance, hours, minutes: distance / (hours + (minutes / 60))

result = avg_speed(distance, hours, minutes)
print(f"The average speed of the vehicle is {result:.1f} km/h")