"""Broadcasting allows NumPy to perform operations on arrays of different shapes automatically.
👉 It "stretches" the smaller array to match the larger array
👉 WITHOUT actually copying data
👉 Makes operations fast and memory efficient
"""
import numpy as np
a = np.array([1, 2, 3, 4])
print(a + 10)
#Here 10 is stretched to [10 10 10 10] This is broadcasting.

a = np.array([1,2,3])
b = np.array([4,5,6])
print(a + b)

a = np.array([[1,2,3],
              [4,5,6]])

b = np.array([10,20,30])
print(a + b)

"""Dimensions are compatible if:

They are equal
OR

One of them is 1

Rule 3:

If not compatible → ❌ Error

🔴 Example That FAILS
a = np.array([[1,2,3],
              [4,5,6]])

b = np.array([10,20])

Shapes:

a → (2,3)

b → (2,)

Compare from right:

3 vs 2 ❌ Not equal
Neither is 1 ❌

👉 Broadcasting fails."""