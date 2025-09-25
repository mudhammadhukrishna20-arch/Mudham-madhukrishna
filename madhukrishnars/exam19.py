#exam
a=int(input("enter a:"))
b=int(input("enter b:"))
print("a+b=",a+b)#addition
print("a-b=",a-b)#subraction
print("a*b=",a*b)#multiplication
print("a/b=",a/b)#division
print("a%b=",a%b)#modulus
print("a**b=",a**b)#exponentiational
print("a//b=",a//b)#floor division



#2222 Initialize the variables
a=int(input("enter a:"))
b=int(input("enter b:"))

# Print original values
print("Before swapping:")
print("a =", a)
print("b =", b)

# Swap using += and -=
a += b  # a = a + b
b = a - b  # b = (a + b) - b = a
a -= b  # a = (a + b) - a = b

# Print swapped values
print("\nAfter swapping:")
print("a =", a)
print("b =", b)



#3333333 Get input from the user
a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))

# Check if the numbers are equal
if a == b:
    print("The numbers are equal.")
else:
    print("The numbers are not equal.")



#44444
def reverse_array(arr):
    start = 0
    end = len(arr) - 1
    
    while start < end:
        # Swap elements
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -= 1
    
    return arr

# Example usage:
my_array = [1, 2, 3, 4, 5]
reversed_array = reverse_array(my_array)
print(reversed_array) 