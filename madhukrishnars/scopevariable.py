#multiplication of numbers
a=int(input("enter a:"))
b=int(input("enter b:"))
def mul(a,b):
    print("mul is:",a*b)
mul(a,b)


#even or odd problem
a=int(input("enter a:"))
b=int(input("enter b:"))
def num(a, b):
    result = a + b
    print("sum is:", result)
    if result % 2 == 0:
        print("The result is even")
    else:
        print("The result is odd")
num(a,b) 

#factorial problem
a=int(input("enter a:"))
def factorial(n):
    result=1
    for i in range(1,n+1):
     result *=i
     return result
    
print(factorial(a))


#largest of the three numbers
a=int(input("enter a"))
b=int(input("enter b"))
c=int(input("enter c"))
def largest_of_three(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=a and b>=c:
        return b
    else:
        return c
    
print(largest_of_three(a,b,c))


#reverse string
str=input("enter string")
def reverse_string(s):
    return s[::-1]

print(reverse_string(str))



#vowels problem
def count_vowels(word):
    vowels="aeiouAEIOU"
    count=0
    for char in word:
     if char in vowels:
      count+=1
    return count

print(count_vowels("prpgraming"))






