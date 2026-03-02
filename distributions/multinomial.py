"""👉 It is an extension of Binomial distribution
👉 Used when there are more than 2 possible outcomes
Binomial =
Fixed number of trials (n)
Only 2 outcomes (success / failure)
Example:
Coin toss → Heads or Tails
🔷 Now Multinomial
Multinomial =
Fixed number of trials (n)
More than 2 outcomes
Each outcome has a probability
Probabilities must add to 1

It has three parameters:
n - number of times to run the experiment.
pvals - list of probabilties of outcomes (e.g. [1/6, 1/6, 1/6, 1/6, 1/6, 1/6] for dice roll).
size - The shape of the returned array.
"""
from numpy import random
x = random.multinomial(n=6, pvals=[1/6, 1/6, 1/6, 1/6, 1/6, 1/6])
#Multinomial samples will NOT produce a single value! They will produce one value for each pval.
print(x)

