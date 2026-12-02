#Napisz program, który określa i wyświetla listę pracowników, których nazwiska podane są wielkimi literami
#po których następują imiona, oddzielone przecinkami.

employees = [("Smith","Lucy"),("Jones","Janet"),("Lee","Jerry"),
   ("Jackson","Peter"),("Johnson","Rick"),
   ("Lewis","Terry"),("Clarke","Robin")]

result = list(map(lambda x: f"{x[0].upper()}, {x[1]}", employees))

for employee in result:
    print(employee)