#Napisz program, który wyświetla uczniów, których wyniki mieszczą się w przedziale od 50 do 70 punktów.

test_results = [
   {"name":"Peter","result":27},
   {"name":"Anna","result":63},
   {"name":"Robert","result":92},
   {"name":"Paul","result":46},
   {"name":"Barbara","result":52}]

selected = list(filter(lambda x: x["result"] >= 50 and x["result"] <= 70, test_results)) #x slownik jednego ucznia

print("Students with results between 50 and 70 points:")

for x in selected:
    print(f"{x['name']}: {x['result']}")