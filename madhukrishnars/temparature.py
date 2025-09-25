temparature = input("Enter the temperature in Celsius: ")
temperature = float(temparature)    
if temperature < 20:  
    print("It's a cold .")
else: 
    if temperature > 20 and temperature < 35: 
        print("It's a warm .")   
    else:
        if temperature >= 35:  
            print("It's a hot .") 