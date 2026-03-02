import numpy as np
a = np.array([1,2,3,4])
np.sum(a)
np.mean(a)
np.median(a)
np.min(a)
np.max(a)
np.argmax(a) #return index of min/max
np.std(a) #measures spread
np.var(a) #variance

"""axis=0 → vertical direction (down)
axis=1 → horizontal direction (across)"""
a = np.array([
    [[1,2],[3,4]],
    [[5,6],[7,8]]
])
"""axis=0 → outer layer
axis=1 → rows
axis=2 → columns

Visual idea:

Layer 0:
[[1 2]
 [3 4]]

Layer 1:
[[5 6]
 [7 8]]
🔹 axis=0
np.sum(a, axis=0)

Adds layer-wise:

[[1+5  2+6]
 [3+7  4+8]]

Result:

[[6 8]
 [10 12]]
🔹 axis=1

Adds row-wise inside each layer.

🔹 axis=2

Adds column-wise inside each row.

"""