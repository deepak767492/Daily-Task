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



