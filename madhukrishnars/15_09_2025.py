#first and last element
import array    
nums=array.array('i',[33,34,35,36,37])  
print(nums[0])  
print(nums[-1]) 
    
#given that 
import array    
nums=array.array('i',[5,10,15,20,25,30])    
#slice first 4 elements
slice_nums=nums[:4]
#calculate sum using a loop
total=0
for num in slice_nums:
    total+=num
    print("sliced array:",slice_nums)
    print("sumL:",total)


#reverse array  
import array    
nums=array.array('i',[4,6,19,33,36])  
reversed_arr=nums[::-1]
print("reversed array:",reversed_arr)

#negative indices
import array
nums=array.array('i',[10,20,30,40,50,60,70])
slice_nums=nums[-5:-2]
print("sliced nums with negative indices:",slice_nums)


# every 2 element
import array