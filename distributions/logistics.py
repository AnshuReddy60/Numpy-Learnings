"""Logistic Distribution is used to describe growth.
Used extensively in machine learning in logistic regression, neural networks etc.
It has three parameters:
loc - mean, where the peak is. Default 0.
scale - standard deviation, the flatness of distribution. Default 1.
size - The shape of the returned array.

Both distributions are near identical, but logistic distribution has more area under the tails, meaning it represents more possibility of occurrence of an event further away from mean.
For higher value of scale (standard deviation) the normal and logistic distributions are near identical apart from the peak.
"""

from numpy import random
x = random.logistic(loc=1, scale=2, size=(2, 3))
print(x)

#Both Normal and Logistic distributions are symmetric continuous distributions.
# However, Logistic distribution has heavier tails and is commonly used in logistic regression,
#  whereas Normal distribution is used for modeling natural continuous data.

from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

data = {
  "normal": random.normal(scale=2, size=1000),
  "logistic": random.logistic(size=1000)
}

sns.displot(data, kind="kde")

plt.show()