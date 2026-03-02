"""Rayleigh distribution is used in signal processing.
It has two parameters:
scale - (standard deviation) decides how flat the distribution will be default 1.0).
size - The shape of the returned array.

👉 It is a continuous distribution
👉 Values are only positive
👉 Used when measuring magnitude (length, speed, signal strength) in ml=noise modeling
Scale = σ (sigma)
It controls how spread out the distribution is.
Larger scale → wider curve
"""
from numpy import random
x = random.rayleigh(scale=2, size=(2, 3))
print(x)
import matplotlib.pyplot as plt
import seaborn as sns
sns.displot(random.rayleigh(size=1000), kind="kde")
plt.show()