#reading data from a life                                                
f=open("data.txt","r")                                                
print(f.read())                                                
print(f.read(5))                                                
f.close() 

#readline()....reads one line at a time                                                
f=open("data.txt","r")                                                
print(f.readline())#first line                                                
print(f.readline())#second line                                                
f.close()




#readlines()....reads all lines and return a list                                                
f=open("data.txt","r")                                                
lines=f.readlines()                                                
print(lines)                                                
f.close()   




#random access file operations                                                
f=open("data.txt","r")                                                
print(f.read(5))                                                
print("pointer at:",f.tell())                                                
f.seek(0)                                                
print(f.read(5))                                                
f.close()                                                 
