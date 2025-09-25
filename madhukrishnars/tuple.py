# access elements in a tuple
colours=('pink','orange','voilet','white','black')
print(colours[0]) # first colour
print(colours[-1]) # last colour

colours=('pink','orange','voilet')
colours[0]='red' # this will give error as tuple is immutable
print(colours)
# Print numbers from 1 to 10
for i in range(1, 11):
    print(i)
for i in range(1, 6):
    # i starts from 1 and goes up to 5
    print("number:", i)
# Calculate the sum of first 5 natural numbers
sum = 0
for i in range(1, 6):
    sum += i
print("Sum of first 5 natural numbers:", sum)
# Multiplication table of 8 up to 10
for i in range(1, 11):
    print(f"8 * {i} = {8 * i}")
number = int(input("enter a number"))
for i in range(1, 11):  # from 1 to 10
    print(number, "x", i, "=", number * i)
for i in range(5, 0, -1):
    #start at 5, stop before 0,decrement by 1
    print(i)
    # print squares of numbers from 1 to 5
for i in range(1, 6):
    print(f"Square of {i} is {i**2}")
# access elements in a tuple
colours=('pink','orange','voilet','white','black')  
print(colours[0]) # first colour
print(colours[-1]) # last colour
colours=('pink','orange','voilet')
colours[0]='red'







