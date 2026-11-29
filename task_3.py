'''DAY 3 — STRINGS, LIST OPERATIONS, AND TUPLES'''

'''Topic 1 — Strings: Indexing, Slicing, Concatenation, and replace()'''

'''15. From the word "Python", display the first character, the last character, and the number of characters.'''

word = "Python"

print(word[0])
print(word[-1])
print(len(word))

'''16. Take a slice of "Python" that gives "yth" and display it.'''
word = "Python"


print(word[1:4])  
print(word[1:-2])

'''17. Store "Raju" and "Kumar" separately. Join them with one space
    and display the full name.'''

first_name = "Raju"
last_name = "Kumar"

full_name = first_name + " " + last_name
print(full_name)

'''18. Start with "Raju Kumer". Use replace() to correct the surname to
    "Kumar". Save the result separately and display both strings.'''

full_name = "Raju Kumer"
corrected_name = full_name.replace("Kumer", "Kumar")
print(full_name)
print(corrected_name)

'''19. In the text "red red blue", replace every "red" with
    "green". Display the new text.'''

text = "red red blue"
new_text = text.replace("red", "green")
print(new_text) 

'''Topic 2 — List CRUD: Create, Read, Update, and Delete'''

'''Create and add'''


'''20. Create a list containing Raju and Ram. Add Arun at the end
    and display the list.'''

names = ["Raju", "Ram"]
names.append("Arun")
print(names)

'''21. Create a list containing Raju, Ram, and Arun. Insert Anita
    immediately before Ram and display the list.'''

names = ["Raju", "Ram", "Arun"]
names.insert(1, "Anita")
print(names)

'''22. Start with a list containing Raju and Ram. Add Anita and Arun
    as separate items using one call to extend(). Display the list.'''

names = ["Raju", "Ram"]
names.extend(["Anita", "Arun"])
print(names)


'''Read
23. Create a list containing Ram, Anita, Ram, and Arun. Find the
    index of the first Ram and count how many times Ram appears.'''


names = ["Ram", "Anita", "Ram", "Arun"]
first_index = names.index("Ram")
count = names.count("Ram")
print(f"Index of first 'Ram': {first_index}")
print(f"Count of 'Ram': {count}")   

'''24. Store 70, 85, 90, and 75 in a list. Display the second mark,
    a slice containing the first two marks, and the list's length.'''

marks = [70, 85, 90, 75]
print(f"Second mark: {marks[1]}")
print(f"First two marks: {marks[0:2]}")
print(f"Length of the list: {len(marks)}")

'''Update
25. Create a list containing Raju, Ram, and Anita. Replace Ram
    with Ramesh using its position. Display the list and its length.'''

names = ["Raju", "Ram", "Anita"]
names[1] = "Ramesh"
print(names)
print(f"Length of the list: {len(names)}")

'''26. Put 80, 65, 90, and 75 in a list. Sort the marks from lowest
    to highest and display the list.'''


marks = [80, 65, 90, 75]
marks.sort()
print(marks)

'''27. Create a list containing 80, 65, and 90 in that order. Reverse
    its current order and display the list.'''

marks = [80, 65, 90]
marks.reverse()

print(marks)

'''Delete
28. Create a list containing Ram, Anita, Ram, and Arun. Remove the
    first Ram by value and display the remaining names.'''

names = ["Ram", "Anita", "Ram", "Arun"]
names.remove("Ram") 
print(names)

'''29. Create a list containing Raju, Ram, and Anita. Use pop() to
    remove the item at index 1. Display the removed item and the list.'''

names = ["Raju", "Ram", "Anita"]
removed_item = names.pop(1)
print(f"Removed item: {removed_item}")
print(f"Remaining list: {names}")   


'''30. Create a list containing Raju, Ram, and Anita. Use pop() with
    no index. Display the removed item and the remaining list.'''

names = ["Raju", "Ram", "Anita"]
removed_item = names.pop()  
print(f"Removed item: {removed_item}")
print(f"Remaining list: {names}")   

'''31. Create a list containing Raju, Ram, Anita, and Arun. Use one
    del statement with a slice to delete the first two names.
    Display the remaining list.'''

names = ["Raju", "Ram", "Anita", "Arun"]
del names[0:2]      
print(names)


















