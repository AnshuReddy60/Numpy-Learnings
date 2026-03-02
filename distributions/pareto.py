"""Pareto Distribution
A distribution following Pareto's law i.e. 80-20 distribution (20% factors cause 80% outcome).
It has two parameter:
a - shape parameter.
size - The shape of the returned array.

👉 Continuous distribution
👉 Models situations where small number of things have large impact
This is based on the famous:
80–20 Rule (Pareto Principle)
80% of wealth owned by 20% of people
80% of sales from 20% of customers
80% of bugs from 20% of code

a = shape parameter
Small a → heavier tail
Large a → values decrease faster

Real-Life Uses
Wealth distribution
File size distribution
Internet traffic
Business revenue modeling
"""
from numpy import random
x = random.pareto(a=2, size=(2, 3))
print(x)
import matplotlib.pyplot as plt
import seaborn as sns
sns.displot(random.pareto(a=2, size=1000))
plt.show()