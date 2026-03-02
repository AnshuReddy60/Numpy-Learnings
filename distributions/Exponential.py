"""Exponential distribution is a continuous probability distribution that models the time between independent events occurring at a constant average rate.
It is a continuous distribution
👉 It models time between events
Very important:
It does NOT count events
It measures waiting time until the next event
It has two parameters:
scale - inverse of rate ( see lam in poisson distribution ) defaults to 1.0.
size - The shape of the returned array.
Example Understanding

If:

scale = 2

It means:
👉 Average waiting time is 2 units

If λ = 5 events per hour
Then average waiting time = 1/5 = 0.2 hours
Poisson distribution deals with number of occurences of an event in a time period 
whereas exponential distribution deals with the time between these events.
"""
from numpy import random
x=random.exponential(scale=2,size=(2,3))
print(x)

from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot(random.exponential(size=1000), kind="kde")

plt.show()