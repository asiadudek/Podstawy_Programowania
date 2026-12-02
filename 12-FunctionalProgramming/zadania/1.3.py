#Napisz program, który zamienia prędkość w metrach na sekundę na prędkość w kilometrach na godzinę. 

def ms_to_kmh(ms):
    return ms * 3.6 

ms = float(input("Enter speed in meters per second: "))

result = ms_to_kmh(ms)
print(f"Speed in kilometers per hour {result:.0f} km/h")