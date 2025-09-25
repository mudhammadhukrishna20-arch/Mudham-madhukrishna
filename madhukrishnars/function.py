def greet():
 print("welcome to python programming ")
greet()

#passing parameters and arguments
def greet_user(name):
 print("hello,",name)
 #calling funtion with argument
greet_user("hero")


 #positional arguments
def add(a,b):
  print("sum is:",a+b)
add(5,10)


# keyword argument by parameters
def introduce(name,age):
  print(f"my name is{name} and i am {age} years old")
introduce(age=19,name="madhu")

#default arguments
def greet(name="guest"):
  print("hello,",name)
greet()
greet("ram")
  

#local and global variable
#global variable
X=100
def func():
  #local variable
  Y=50
  print("inside function X=",X) # access global
  print("inside funtion,Y=",Y) # local 

func()
print("outside function,X=",X) # accessible #
# print(Y)  # This will cause an error because Y is local