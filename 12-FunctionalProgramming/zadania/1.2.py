#napisz program, który pobiera dwie liczby całkowite z klawiatury i oblicza ich średnią arytmetyczną.


n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

mean = lambda x,y: (x+y)/2

result = mean(n1,n2)
print(f"The arithmetic mean of {n1} and {n2} is {result}")