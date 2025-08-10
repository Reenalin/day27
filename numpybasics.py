import numpy as np

arr = np.array([1, 2, 3, 4])
zeros = np.zeros((2, 3))
ones = np.ones((2, 3))
range_arr = np.arange(0, 10, 2)      
linspace_arr = np.linspace(0, 1, 5)  

print(arr.shape)  
print(arr.ndim)  
print(arr.size)  
print(arr.dtype)  

print(np.sum(arr))  
print(np.mean(arr))
print(np.max(arr))  
print(np.argmin(arr)) 

reshaped = np.reshape(arr, (2, 2))
transposed = reshaped.T
concatenated = np.concatenate([arr, [5, 6]])
unique_vals = np.unique([1, 2, 2, 3, 3, 3])
print(unique_vals) 
