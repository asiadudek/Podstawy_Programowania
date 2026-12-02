#Tablica zawiera liczby od 1 do 20. Napisz program, który oblicza i wyświetla ich trzecią potęgę

numbers = list(range(1,21))

cubes = list(map(lambda x: x**3, numbers))
print(f"Numbers: {numbers}")
print()
print(f"Cubes: {cubes}")
