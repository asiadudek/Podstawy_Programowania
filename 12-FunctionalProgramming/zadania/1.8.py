
name = input("Enter name: ")
last_name = input("Enter lastname: ")

initials = lambda name, last_name: name[0].upper() + "." + last_name[0].upper()
result = initials(name, last_name)
print(f"Initials: {result}")