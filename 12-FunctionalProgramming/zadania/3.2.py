#napisz program, który oblicza i wyświetla liczbę liter w każdym słowie

sentence = "I completely agree with you"
result = list(map(lambda x: len(x), sentence.split()))
print(result)