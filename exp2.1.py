import numpy as np

#create a NumPy array from a Python list?
list1 = [1, 2, 3, 4, 5, 6]
arr = np.array(list1)
print(arr)
import numpy as np

#calculate the mean of a NumPy array?
mean_value = np.mean(arr)
print(mean_value) 
import numpy as np

#How do you reshape a NumPy array?
reshaped = arr.reshape(2, 3)  
print(reshaped) 

#Create a NumPy array from a python tuple
py_tuple = (10, 20, 30)
array = np.array(py_tuple)
print(array)  

#Finding third and fourth elements from the following array and add them
third = arr[2]    
fourth = arr[3]
sum1 = third + fourth
print("Sum:",sum1)
