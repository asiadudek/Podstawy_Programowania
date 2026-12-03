#Napisz program, który tworzy wykres słupkowy pokazujący całkowitą liczbę medali zdobytych przez każdy kraj. Dodaj tytuł wykresu i opisy osi x i y

import matplotlib.pyplot as plt

medals = [
    {"country": "Denmark", "gold": 2, "silver": 4, "bronze": 6},
    {"country": "Finland", "gold": 5, "silver": 0, "bronze": 4},
    {"country": "USA", "gold": 12, "silver": 5, "bronze": 11},
    {"country": "Peru", "gold": 0, "silver": 1, "bronze": 7},
]

countries = list(map(lambda x: x["country"], medals)) 
total_medals = list(map(lambda x: x["gold"] + x["silver"] + x["bronze"], medals))

plt.bar(countries, total_medals) #rysuje slupki
plt.title("Totals medals")
plt.xlabel("Country")
plt.ylabel("Number of medals")
plt.show()
