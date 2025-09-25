# print(1)
# print(2)
# print(3)
# print(4)
# print(5)
# print(6)

for i in range(7):
    print(i)
    print("done")

count=0
while count<=10:
    print(count)
    count+=1    # count=count+1

marks = 1
while marks!=0:
    marks = int(input("Enter marks: "))
    if marks>90:
        print("grade A")
    elif marks>=80:
        print("grade b")
    elif marks>=50:
        print("grade c")
    else:
        print("friend kuda fail")
        