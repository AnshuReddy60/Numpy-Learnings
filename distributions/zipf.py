"""👉 Discrete distribution
👉 Also follows power law
👉 Used when ranking matters

Zipf's Law: In a collection, the nth common term is 1/n times of the most common term.
E.g. the 5th most common word in English occurs nearly 1/5 times as often as the most common word.

It has two parameters:
a - distribution parameter.
size - The shape of the returned array.

In natural language:
Most common word appears very frequently
Second most common appears half as much
Third most common appears one-third as much

This is called:
Zipf’s Law

🔹 Example
Word frequency in English:

1st most common word → “the”
2nd → “of”
3rd → “and”

Frequency decreases as rank increases.
"""

from numpy import random
x = random.zipf(a=2, size=(2, 3))
print(x)
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns
x = random.zipf(a=2, size=1000)
sns.displot(x[x<10])
plt.show()
