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

'''Add and update'''

'''4. Create a dictionary with Arun's name and marks 78. Add a city
   field with the value "Hyderabad" using key assignment. Display
   the dictionary.'''

student = {"name": "Arun's","marks":78}
student["city"]= "Hyderabad"
print(student)

'''5. Create a dictionary with Raju's name. Use setdefault() to add
   section A. Call it again for the same key with default section B.
   Display the dictionary after each call.'''

student = {"name": "Raju's"}
student.setdefault("Section" , "A")
print(student)
student.setdefault("Section" , "B")
print(student)

'''6. Create a dictionary with Anita's name and marks 82. Change her
   marks to 92 using key assignment. Display the record before
   and after the correction.'''

student = {"Name":"Anita's","Marks":82}
print(student)
student["Marks"] = 92
print(student)

'''7. Create a dictionary with Meena's name and marks 88. Use one call
   to update() to change her marks to 95 and add section B. Display
   the result.'''

student = {"Name": "Meena's","Marks":88}
print(student)
student.update({"Marks":95,"section":"B"})
print(student)


'''Delete

For questions 8–11, start with a fresh dictionary with these fields
in this order: name = Raju, marks = 85, section = A, city = Hyderabad.'''

'''8. Delete the section entry using del. Display the remaining record.'''

student = {"Name":"Raju","Marks":85,"Section":"A","City":"Hyderabad"}
print(student)
del student["Section"]
print(student)

'''9. Remove the marks entry using pop(). Display the returned value
   and the remaining record.'''

student = {"Name":"Raju","Marks":85,"Section":"A","City":"Hyderabad"}
student.pop("Marks")
print(student)

'''10. Use popitem() once. Display the returned pair and the remaining
    record.'''

student = {"Name":"Raju","Marks":85,"Section":"A","City":"Hyderabad"}
student.popitem()
print(student)

'''11. Empty the dictionary using clear(). Display the dictionary
    and its length.'''

student = {"Name":"Raju","Marks":85,"Section":"A","City":"Hyderabad"}
student.clear()
print(student)

'''PART B — SETS

Create, read, and update'''

'''12. Store Raju, Anita, Raju, Arun, and Anita in a list. Convert it
    to a set. Display the number of registrations in the list and
    the number of unique names in the set.'''

name = ["Raju","Anita","Raju","Aurn","Anita"]

unique_names = set(name)

print(len(name))
print(len(unique_names))

'''13. Create an empty set. Use add() to add Kiran twice. Display how
    many values the set contains.'''

name = set()
name.add("kiran")
name.add("kiran")

print(name)
print(len(name))

'''14. Create a set with Raju, Anita, and Arun. Display whether Anita
    is present and whether Meena is present.'''

students = {"Raju","Anita","Arun"}
print("Is Anita present?", "Anita" in students)
print("Is Meena present?", "Meena" in students)

'''15. Start with a set containing Raju and Anita. Use update() to add
    Meena, John, and Raju in one call. Display the resulting set
    and its length.'''

student = {"raju","anita"}
student.update(["meena","john","raju"])
print(student)

'''16. A set contains Raju, Anita, and Arun. Correct Arun to Varun.
    Display whether Arun and Varun are present after the correction.'''

name = {"raju","anita","arun"}
name.remove("arun")
name.add("varun")

print("Is arun is presrnt","arun" in name)
print("Is varun is presrnt","varun" in name)

'''17. Create a set containing pen, pencil, and eraser. Use remove()
    to delete pencil. Display the remaining values.'''

stationery = {"pen", "pencil", "eraser"}

stationery.remove("pencil")

print("Remaining items:", stationery)

'''18. Create a set containing Delhi, Pune, and Kochi. Use discard()
    with Mumbai. Display the set's length before and after the call.'''


cities = {"Delhi", "Pune", "Kochi"}

print("Length before discard:", len(cities))

cities.discard("Mumbai")

print("Length after discard:", len(cities))
print("Cities:", cities)

'''19. Create a set containing notes.txt, report.pdf, and photo.png.
    Use pop() to take out any one file name. Display the returned
    file name and the files still waiting.'''

files = {"notes.txt", "report.pdf", "photo.png"}

removed_file = files.pop()

print("Removed file:", removed_file)
print("Files still waiting:", files)


'''20. Create a set containing red, green, and blue. Use clear()
    and display the set's length.'''

colors = {"red", "green", "blue"}

print("Before clear:", colors)

colors.clear()

print("After clear:", colors)
print("Length of set:", len(colors))