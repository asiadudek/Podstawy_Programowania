#Napisz program, który tworzy wykres słupkowy pokazujący temperatury odnotowane w miastach

import matplotlib.pyplot as plt

temperatures = {"Krakow":7,"Warszawa":-2,"Sopot":4,"Koszalin":-1,"Opole":3}

cities = list(map(lambda city: city, temperatures))
values = list(map(lambda city: temperatures[city], temperatures))

plt.bar(cities, values)
plt.xlabel("Citiy")
plt.ylabel("Temperature (°C)")
plt.title("Temperatures in cities")
plt.show()
