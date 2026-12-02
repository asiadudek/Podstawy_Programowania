#Napisz program, który oblicza i wyświetla kwoty transakcji w złotych polskich

transactions_in_eur = [15.90, 38.47, 4.07, 132.70, 9.15]
transactions_in_pln = map(lambda x: x * 4.5, transactions_in_eur)
print(list(transactions_in_pln))