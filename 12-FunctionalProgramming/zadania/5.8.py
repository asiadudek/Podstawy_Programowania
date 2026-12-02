#Napisz program, który oblicza i wyświetla wyniki uczniów równe lub większe od następującej minimalnej liczby punktów 
#potrzebnych do zaliczenia kursu:
#70
#40
#30


results = [37, 51, 44 ,23, 78, 92, 39, 84, 83, 51]

def min_pts(limit):
   return lambda pts: pts>=limit

print(f"Min 70 points: {list(filter(min_pts(70), results))}")
print(f"Min 40 points: {list(filter(min_pts(40), results))}")
print(f"Min 30 points: {list(filter(min_pts(30), results))}")