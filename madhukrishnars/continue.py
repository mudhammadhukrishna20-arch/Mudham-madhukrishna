#used to skip the current iteration and continue with the next one.
for i in range(1, 11):
    if i == 5:
        print("skipping number 5")
        continue
    print("Number:", i)

#skip the multiples of 3
for number in range(1, 33):
    if number % 3 == 0:
        print("skipping multiples of 3")
        continue
    print("Number:", number)
    
    