#Zdefiniuj anonimową funkcję is_even(number), która sprawdza, czy liczba jest parzysta. 

number = int(input("Enter number: "))
is_even = lambda number: number % 2 == 0
result = is_even(number)
print(f"The number {number} is even {result}")