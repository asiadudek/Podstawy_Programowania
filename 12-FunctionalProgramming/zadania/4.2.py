#Napisz program, który wyświetla wartości prędkości wyższe niż dozwolona prędkość

speeds = [48, 47, 54, 50, 42, 68, 39, 46]

speed = list(filter(lambda x: x > 50, speeds))
print("Speed too high: ", end="")
for s in speed:
    print(s, end=" ")