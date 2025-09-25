#multiple exceptions
try:
    num=int("abc")
    result=10/0
exceptvalueerror:
print("X invalid number")
exceptzerodivisionerror:
print("X cannot divie by zero")
finally:
print("done")
]


#catch any exception
try:
    f=open("data.txt")
except exceptions as e:
    print("error",e)
finally:
    print("file handling attempted")
