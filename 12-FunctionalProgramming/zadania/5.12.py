#Napisz program, który wyświetla dane krajów, które zdobyły co najmniej 10 medali. 

medals = [
    {"country": "Denmark", "gold": 2, "silver": 4, "bronze": 6},
    {"country": "Finland", "gold": 5, "silver": 0, "bronze": 4},
    {"country": "USA", "gold": 12, "silver": 5, "bronze": 11},
    {"country": "Peru", "gold": 0, "silver": 1, "bronze": 7},
]

top = list(filter(lambda x: x["gold"] + x["silver"] + x["bronze"] >= 10, medals))

print("COUNTRIES WITH AT LEAST 10 MEDALS")
for x in top:
    print(f"{x['country']}: {x['gold']},{x['silver']},{x['bronze']}")