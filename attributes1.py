"""| flatten     | ravel            |
| ----------- | ---------------- |
| Copy        | View             |
| More memory | Memory efficient |
a.ravel()

transpose()
👉 Swaps rows and columns
a.transpose()

swapaxes()
👉 Swap specific axes
a.swapaxes(0,1) same as transpose for 2d arrays but useful for 3d
"""
#expand_dims() 👉 Adds new dimension
import numpy as np
b = np.array([1,2,3])
print(np.expand_dims(b, axis=0))

#squeeze() 👉 Removes dimensions of size 1
c = np.array([[[1,2,3]]]) #(1,1,3)
np.squeeze(c) #(3,)  Removes unnecessary 1-dimensions.
