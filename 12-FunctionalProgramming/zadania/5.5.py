#Tablica zawiera liczby od 1 do 20. Napisz program, który wyświetla tylko liczby podzielne przez 2 i 3 bez reszty. 

numbers = list(range(1, 21))

result = list(filter(lambda x: x % 2 == 0 and x % 3 == 0, numbers))

print(f"Numbers divisible by 2 and 3: {result}")