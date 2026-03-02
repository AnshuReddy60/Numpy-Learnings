
#Uniform Distribution - in uniform distribution each number has equal chance, Used to describe probability where every event has equal chances of occuring.
x = random.uniform(size=(2, 3))
print(x)
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns
sns.displot(random.uniform(size=1000), kind="kde")
plt.show()
print(x)
