'''PART A — DICTIONARIES'''
'''Create and read'''

'''1. Store Raju's name, age 24, and marks 85 in a dictionary. Display
   his marks using the key "marks".'''

student = {"name":"raju","age":24,"marsk":85}
print(student)
print("raju marks: ",student["marsk"])

'''2. Create a dictionary with Anita's name and marks 90. Use get()
   to read her section. Display "Section not assigned" if the key
   is missing.'''

student = {"name":"Anita","marks":90,}
section = student.get("section","Section not assigned")
print("Anita section: ",section)

'''3. Create a dictionary with Meena's name, age 21, and marks 88.
   Display the keys, values, and key–value pairs separately using
   keys(), values(), and items().'''

student = {"name":"meena's","age":21,"marks":88}
keys = student.keys()
values = student.values()
items = student.items()

print(keys)
print(values)
print(items)

