from unittest.mock import patch

#used to stop the loop completly when a condition is met.
for number in range(1, 10):
    if number == 5:
        print("breaking the loop at number 5")
        break
    print("number:", number)

    #find first even number
for number in range (1,10):
    if number%2!=0:
        continue
    print("even number:",number)



numbers=[1,3,7,10,5,8]

for num in numbers:
    if num % 2 == 0:
        print("first even number found:",num)
        break
      
else:
    print("no even number found")

while True:
 user_input=input("enter '0420' to stop: ")
 if user_input == '0420':
     print("logined")
     break
 else:
     print("try again")