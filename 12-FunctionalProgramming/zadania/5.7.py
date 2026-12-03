#Oblicz i wyświetl całkowitą liczbę punktów zdobytych przez zawodników bez najwuekszej i najmniejszej wartosci

scores = [(17,15,16,17,15),
 (16,18,19,17,19),
 (19,15,15,19,18),
 (18,17,19,15,16)]

totals = list(map(lambda x: sum(x) - min(x) - max(x), scores))
print(totals)