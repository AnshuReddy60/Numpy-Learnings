#Random means something that can not be predicted logically.
#Random numbers generated through a generation algorithm are called pseudo random
import numpy as np
from numpy import random
x=random.randint(100)
y=random.rand()
z=random.randint(100,size=(5))
a=random.randint(100,size=(3,5))
b=random.rand(5)
print(x)  
print(y)
print(z)
print(a)
print(b)

#The choice() method allows you to generate a random value based on an array of values.
#The choice() method takes an array as a parameter and randomly returns one of the values.
x = random.choice([3, 5, 7, 9])
x = random.choice([3, 5, 7, 9], size=(3, 5)) #Generate a 2-D array that consists of the values in the array parameter (3, 5, 7, and 9):
print(x)

#seed -> np.random.seed() — Control Randomness Normally random numbers change every run.
# But in ML experiments we need same output every time.

np.random.seed(42)
np.random.rand(3) #output same

#shuffle() — Randomly Rearrange Elements Used to randomly reorder array elements.
# Very useful in ML (shuffle dataset before training).
a = np.array([1,2,3,4,5])
np.random.shuffle(a)

a = np.array([[1,2,3],
              [4,5,6],
              [7,8,9]])

np.random.shuffle(a)

"""Output:

[[4 5 6]
 [1 2 3]
 [7 8 9]]

👉 It shuffles rows, not individual elements."""