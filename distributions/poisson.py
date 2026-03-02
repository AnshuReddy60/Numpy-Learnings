"""🎯 Binomial
You throw 20 darts.
How many hit the center?
→ Fixed 20 attempts.
📞 Poisson
How many calls come to customer care in 1 hour?
→ We don’t know how many "attempts"
→ We only know average calls per hour.

When:
n is very large , p is very small
👉 Binomial distribution approximates Poisson
This is called:
Poisson approximation to Binomial
Example:
If a factory makes 10,000 bulbs and probability of defect is 0.0001
→ Instead of binomial, we use Poisson.

Binomial distribution counts number of successes in a fixed number of trials with probability p.
Poisson distribution counts number of events occurring in a fixed interval with known average rate λ.
"""

#Poisson Distribution is a Discrete Distribution.
# It estimates how many times an event can happen in a specified time. e.g. If someone eats twice a day what is the probability he will eat thrice?
# It has two parameters:
# lam - rate or known number of occurrences e.g. 2 for above problem.
# size - The shape of the returned array.

#Generate a random 1x10 distribution for occurrence 2:
from numpy import random
x = random.poisson(lam=2, size=10)
print(x)

"""Difference Between Normal and Poisson Distribution
Normal distribution is continuous whereas poisson is discrete.
But we can see that similar to binomial for a large enough poisson distribution it will become similar to normal distribution with certain std dev and mean."""

