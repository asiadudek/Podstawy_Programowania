#Napisz program, który oblicza całkowitą wartość produktów w magazynie.

stock = [(20, 5.50),(15, 8.30),(37, 3.85),(4, 11.60)]
values = map(lambda x: x[0] * x[1], stock)
total = sum(values)
print(f"Total value of products in stock: {total}")
