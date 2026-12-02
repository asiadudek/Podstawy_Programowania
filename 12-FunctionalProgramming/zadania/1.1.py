#Zdefiniuj funkcję obliczającą średnią arytmetyczną dwóch liczb.


def avg(x,y): 
    expression = lambda x,y: (x+y)/2
    return expression(x,y) 

# takes two numbers from keyboard
n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

# calculates arightmtic mean and print result
result = avg(n1,n2) 
print(f'The arithmetic mean of the numbers {n1} and {n2} is {result}')


