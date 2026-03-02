"""Now imagine student marks.
Most students score around 70.
Very few get 10.
Very few get 100.
So data looks like this:
Many numbers near middle
Few numbers at extremes
That spreading pattern is called:
NORMAL distribution.
It is also called the Gaussian Distribution after the German mathematician Carl Friedrich Gauss.
It has three parameters:
loc - (Mean) where the peak of the bell exists.
scale - (Standard Deviation) how flat the graph distribution should be.
size - The shape of the returned array."""

from numpy import random
y = random.normal(size=(2, 3)) #NumPy automatically assumes:mean (loc) = 0standard deviation (scale) = 1 So it generates numbers centered around 0.
x = random.normal(loc=1, scale=2, size=(2, 3)) # 
print(x)
print(y)

from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns
sns.displot(random.normal(size=1000), kind="kde")
plt.show()
