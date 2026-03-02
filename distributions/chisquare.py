"""👉 It is a continuous distribution
👉 It is always positive
👉 It is used mainly in statistical testing

Chi Square distribution is used as a basis to verify the hypothesis.
It has two parameters:
df - (degree of freedom). df=categories−1
df = how many values can change freely
size - The shape of the returned array.

depends on degrees of freedom
If df is small (like 1 or 2):
Highly skewed
Long tail
If df increases (like 10 or 20):
Becomes more symmetric
Looks similar to Normal distribution
"""
from numpy import random
x = random.chisquare(df=2, size=(2, 3))
print(x)