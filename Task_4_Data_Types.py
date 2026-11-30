'''Topic 1 — Data Types'''
'''1. Display the type of each value: -12, 0, 12.0, and the text "-12".'''

print(type(-12))
print(type(0))  
print(type(12.0))     
print(type("-12"))     

'''2. A download took 4.75 seconds. Store the time as a number,
   then store "4.75 seconds" as text. Display the type of each.'''

time_number = 4.75
time_text = "4.75 seconds"  
print(type(time_number))
print(type(time_text))

'''3. Create a complex number with real part 4 and imaginary part -3.
   Display the two parts separately.'''

# Create a complex number
num = 4 - 3j

# Display real and imaginary parts separately
print("Complex Number:", num)
print("Real Part:", num.real)
print("Imaginary Part:", num.imag)

'''4. Store False in a variable and display its type. Assign the text
   "False" to the same variable and display its type again.'''

a = False
print(type(a))

b = "False"
print(type(b))

'''Topic 2 — Boolean Values and Comparison Operators'''

'''5. A shop has 8 notebooks in stock, and a customer wants 10.
   Display whether the stock is enough to fill the order.'''

stock = 8
custmer_want = 10

if 8 >= 10:
    print("fill the order")

else :
    print("stock is not enough")

'''6. Two boxes each weigh 5 kg. Display whether their weights are
   equal and whether their weights are different.'''

box1 = 5
box2 = 5

if box1 == box2:
    print("weights are equal")

else :
    print("weights are different")
    
'''7. A file is 12 MB. The upload limit is 12 MB. Display whether the
   file size is within the limit, including the limit itself.'''

file_size = 12
upload_size = 12

if file_size >= upload_size :
    print("file size is within the limit")

else :
    print("including the limit itself")

'''8. Two tasks took 6 seconds and 9 seconds. Display whether the first
   task took less time and whether the second task took more time.'''

task1 = 6
task2 = 9

print("Did the first task take less time?", task1 < task2)
print("Did the second task take more time?", task2 > task1)

'''Topic 3 — Sequences: Indexing, Slicing, and Length'''

'''9. Store the months May, January, March, and July in that order.
   Display the list and then display the item at index 2.'''

months = ["May","January","March","July"]

print("months : ",months)
print("month of index 2",months[2])

'''10. Store 45, 60, 75, 90, and 100 in a list. Use a negative index
    to display the second-last value.'''

store = [45, 60, 75, 90, 100]

print("store:",store)
print("the secound-last value in index:",store[-2])

'''11. Store 12, 24, 36, 48, and 60 in a list. Use a slice to display
    the values from the second through the fourth item.'''

store = [12,24,36,48,60]
print(store)
print("Original list:", store)
print("Sliced list:", store[1:4] )

'''12. Store five city names in a list. Display the number of items
    and a slice containing every city except the first one.'''

city =  ["Hyderabad", "Mumbai", "Delhi", "Chennai", "Bangalore"]

print("city: ", city)
print("Number of city: ", len(city))
print("city except the first one : ",city[1:])

'''Topic 1 — Strings'''

'''13. Use the file name "report.pdf". Display the part before the dot
    and the three letters after the dot using slices.'''

file_name = "report.pdf"
print("file name: ",file_name[0:6])
print("File extension:",file_name[7:10])

'''14. Store "weekly" and "report" as separate strings. Join them with
    a hyphen between them and display the result.'''

word1 = "weekly"
word2 = "report"

joining = word1 + "_" + word2

print("joining string:", joining)

'''15. Use the text "The room is blue". Replace "blue" with "green".
    Save the result separately and display both strings.'''

text = "The room is blue"
new_text = text.replace("blue","green")
print("original string:", text)
print("update string:",new_text)

'''16. Start with the text "cat dog cat". Replace every "cat" with
    "bird" and display the result.'''

text = "cat dog cat"
new_text = text.replace("cat","bird")
print("original string:", text)
print("update string:",new_text)

'''17. Use the text "internship". Display its second-last character
    and its total number of characters.'''

text = "internship"
print(text[-2])
print(len(text))

'''Topic 2 — List CRUD and Methods'''

'''18. Create a list containing "notes.txt" and "report.pdf". Add
    "photo.png" at the end and display the resulting list.'''

file = ["notes.txt", "report.pdf"]
file.append("photo.png")
print(file)

'''19. A queue contains Neha, Kiran, and Asha, in that order.
    Insert Dev before Kiran and display the resulting queue.'''

queue = ["Neha","kiran","Asha"]
queue.insert(1,"Dev")
print("Queue : ", queue)

'''20. One list contains Monday and Tuesday. A second list contains
    Wednesday and Thursday. Add the days from the second list to
    the end of the first as separate items in one operation.'''

day1 = ["Monday","Tuesday"]
day2 = ["Wednesday","Thursday"]

day1.extend(day2)

print("update list",day1)

'''21. A list contains tea, coffee, tea, and juice. Find the first
    index of tea and count how many times tea appears'''

contains = ["Tea","Coffe","Tea","Juice"]
print("first index of tea:", contains.index("Tea"))
print("count how many time tea appears:", contains.count("Tea"))

'''22. A list contains the marks 72, 58, and 86. Correct 58 to 68 by
    its position and display the list.'''
marks = [72,58,86]
marks[1] = 68
print(marks)

'''23. Store 42, 17, 35, and 60 in a list. Sort it from lowest to
    highest and display it. Reverse that sorted list and display it.'''

number =  [42,17,35,60]
number.sort()
print("lowest to highest:",number)

number.reverse()
print("reverse number:",number)

'''24. A shopping list contains milk, bread, milk, and eggs. Remove
    only the first milk by value and display what remains.'''

shoping_list = ["milk","bread","milk","eggs"]
shoping_list.remove("milk")
print(shoping_list)

'''25. Store Delhi, Pune, and Kochi in a list. Remove the first city
    and display both the removed city and the remaining list.'''

city = ["Delhi","Pune","Kochi"]

city_remove = city.pop(0)
print("city remove",city_remove)
print(city)

'''26. Store red, blue, green, and yellow in a list. Delete the two
    middle colours using one del statement and display the list.'''

colours = ["red","blue","green","yellow"]
del colours[1:3]
print("reaming colours:", colours)

'''27. Store three file names in a list. Use clear() to empty it,
    then display the empty list and its length.'''

names = ["Raju","Shyam","Ram"]
names.clear()
print(names)
print(len(names))

'''Topic 3 — Tuples'''

'''28. Store the screen dimensions 1280 and 720 in a tuple. Display
    its type, the height using a negative index, and its length.'''

dimensions = (1280, 720)
print(type(dimensions))
print(dimensions[-1])
print(len(dimensions))

'''29. Store 12, 15, 12, and 18 in a tuple. Display a slice containing
    the middle two values. Find the first index of 12 and count
    how many times it appears.'''

numbers = (12, 15, 12, 18)
print("middle two value",numbers[1:3])
print(numbers.index(12))
print(numbers.count(12))

'''30. Create a one-item tuple containing "Monday". Display the tuple
    and its type'''

days = ( "monday", )
print(days)
print(type(days))

'''31. Store the coordinates 5, 8, and 12 in a tuple. Make a new
    tuple with the middle value changed to 10. Keep the other
    entries in the same order and display both tuples.'''

coordinates = (5,8,12)
new_coordinates = (coordinates[0],10,coordinates[2])
print(coordinates)
print(new_coordinates)
