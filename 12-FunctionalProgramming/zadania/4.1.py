#napisz program, który wyświetla osoby, których nazwiska zaczynają się na literę „J”

employees = ["SMITH Lucy", "JONES Janet", "LEE Jerry",
             "JACKSON Peter", "JOHNSON Rick",
             "LEWIS Terry", "CLARKE Robin"]

emp = filter(lambda x: x[0] == "J", employees)

for employee in emp:
    print(employee)