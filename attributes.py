#Shape tells us how many rows and columns (or dimensions) an array has.It returns a tuple.
import numpy as np
arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])
print(arr.shape)

#Reshaping
"""
Reshaping means changing the shape of an array.
The shape of an array is the number of elements in each dimension.
By reshaping we can add or remove dimensions or change number of elements in each dimension."""
#1D-2D
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
newarr = arr.reshape(4, 3)
print(newarr)
#The outermost dimension will have 4 arrays, each with 3 elements

#1D-3D
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
newarr = arr.reshape(2, 3, 2)
print(newarr)
#The outermost dimension will have 2 arrays that contains 3 arrays, each with 2 elements

newarr.reshape(-1) #flattening the array

#Iteration
arr = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
for x in np.nditer(arr):
  print(x)

#JOIN

"""Joining means putting contents of two or more arrays in a single array.
In SQL we join tables based on a key, whereas in NumPy we join arrays by axes.
We pass a sequence of arrays that we want to join to the concatenate() function, along with the axis. If axis is not explicitly passed, it is taken as 0."""
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
arr = np.concatenate((arr1, arr2))
print(arr)

#Join two 2-D arrays along rows (axis=1)
arr1 = np.array([[1, 2], [3, 4]])
arr2 = np.array([[5, 6], [7, 8]])
arr = np.concatenate((arr1, arr2), axis=1)
print(arr)

"""Stacking is same as concatenation, the only difference is that stacking is done along a new axis.
We can concatenate two 1-D arrays along the second axis which would result in putting them one over the other, ie. stacking.
We pass a sequence of arrays that we want to join to the stack() method along with the axis. If axis is not explicitly passed it is taken as 0."""
#NumPy provides a helper function: hstack() to stack along rows.
#NumPy provides a helper function: vstack() to stack along cols.
#NumPy provides a helper function: dstack() to stack along height.

"""Splitting is reverse operation of Joining.
Joining merges multiple arrays into one and Splitting breaks one array into multiple.
We use array_split() for splitting arrays, we pass it the array we want to split and the number of splits."""

arr = np.array([1, 2, 3, 4, 5, 6])
newarr = np.array_split(arr, 3)
print(newarr)

"""You can search an array for a certain value, and return the indexes that get a match.
To search an array, use the where() method."""
arr = np.array([1, 2, 3, 4, 5, 4, 4])
x = np.where(arr == 4)
x1= np.where(arr%2 == 0)
x2 = np.where(arr%2 == 1)

"""There is a method called searchsorted() which performs a binary search in the array, and returns the index where the specified value would be inserted to maintain the search order.
The searchsorted() method is assumed to be used on sorted arrays."""
arr = np.array([6, 7, 8, 9])
x = np.searchsorted(arr, 7)
x = np.searchsorted(arr, 7, side='right') 
x = np.searchsorted(arr, [2, 4, 6])
print(x)

"""Sorting means putting elements in an ordered sequence.
Ordered sequence is any sequence that has an order corresponding to elements, like numeric or alphabetical, ascending or descending.
The NumPy ndarray object has a function called sort(), that will sort a specified array."""

arr = np.array([3, 2, 0, 1])
print(np.sort(arr))

"""Selecting only some elements from an array based on a condition."""
arr = np.array([1,2,3,4,5,6,7])
filter_arr = arr % 2 == 0

arr = np.array([41, 42, 43, 44])
x = [True, False, True, False]
newarr = arr[x]
print(newarr)