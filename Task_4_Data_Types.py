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
