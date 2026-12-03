#Napisz program, który oblicza procent nieprawidłowo napełnionych butelek.

def wrong_fall(capacity, tolerance): #pojemnosc
    return lambda x: abs(x - capacity) > capacity * tolerance / 100 

capacity = 500
tolerance = 2
bottles = [508, 500, 512, 499, 492, 511, 503, 476, 501, 509]

wrong = list(filter(wrong_fall(capacity, tolerance), bottles))

percent = len(wrong) / len(bottles) * 100

print(f"Bottle capacity: {capacity} ml")
print(f"Filling tolerance: {tolerance}%")
print(f"Filled bottles: {len(bottles)}")
print(f"Incorrectly filled bottles: {percent:.0f} %")