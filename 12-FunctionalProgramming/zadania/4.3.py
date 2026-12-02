#Napisz program, który oblicza średnią arytmetyczną ocen, z wyłączeniem ocen ujemnych (2.0).

grades = [3.0, 5.0, 2.0, 3.5, 4.0, 4.0, 3.5, 2.0, 4.0, 2.0]

positive = list(filter(lambda x: x >= 3.0, grades)) 
avg = sum(positive) / len(positive)

print(f"Average of positive grades: {avg:.2f}")