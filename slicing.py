import numpy as np
arr = np.array([1, 2, 3, 4, 5, 6, 7])
print(arr[1:5]) #The result includes the start index, but excludes the end index.
print(arr[5:])  # starting from index 5 to end
print(arr[:4])   #beginning to index 4 
print(arr[-3:-1]) #index 3 from the end to index 1 from the end
print(arr[1:5:2]) # 2,4
print(arr[::2])   #Return every other element from the entire array