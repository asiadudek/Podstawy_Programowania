#Napisz program, który zamienia prędkość w metrach na sekundę na prędkość w kilometrach na godzinę.

ms = int(input("Enter speed in meters per second: "))

ms_to_kmh = lambda ms: ms * 3.6

result = ms_to_kmh(ms)
print(f"{ms} m/s = {result:.0f} km/h")
