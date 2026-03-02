"""i - integer
b - boolean
u - unsigned integer
f - float
c - complex float
m - timedelta
M - datetime
O - object
S - string
U - unicode string
V - fixed chunk of memory for other type ( void )"""

import numpy as np
arr1 = np.array([1, 2, 3, 4])
arr2 = np.array(['anshu', 'reddy', 'veeramalla'])
print(arr1.dtype)
print(arr2.dtype)

#creating array with data type string

arr3 = np.array([1, 2, 3, 4], dtype='S')
arr4 = np.array([1, 2, 3, 4], dtype='i4') #Create an array with data type 4 bytes integer

arr5 = np.array([1.1, 2.1, 3.1])
newarr = arr5.astype('i')
print(newarr)
print(newarr.dtype)