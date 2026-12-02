#Napisz program, który oblicza średnią prędkość pojazdu. 

distance = float(input("Enter distance: "))
hours = int(input("Enter hours: "))
minutes = int(input("Enter minutes: "))

def avg_speed(distance, hours, minutes):
    time = hours + (minutes / 60) 
    return distance / time

result = avg_speed(distance, hours, minutes)
print(f"The average speed of the vehicle is: {result:.1f} km/h")  

