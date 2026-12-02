
from functools import reduce

numbers = [2,4,6,3,7,5]

even = list(filter(lambda x: x % 2 == 0, numbers))
sum_even = reduce(lambda a, b: a + b, even)

print("Total of even numbers:", sum_even)