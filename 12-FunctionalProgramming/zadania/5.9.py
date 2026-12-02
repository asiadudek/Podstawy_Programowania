#Napisz program wyświetlający nazwy miast, w których odnotowano dodatnie temperatury. 

measurements = {"Krakow":7,"Warszawa":-2,"Sopot":4,"Koszalin":-1,"Opole":3}

temperatures = list(filter(lambda t: t[1] > 0, measurements.items()))

print(f"Cities with positive temperatures: ", end="")
for city in temperatures:
    print(city[0], end=" ")
