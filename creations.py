#np.zeros() 👉 Creates array filled with 0
import numpy as np
b = np.array([[1,2,3],[4,5,6]])
print(np.zeros(5))
print(np.ones(5))
print(np.empty(3)) #It just allocates memory.✔ Faster than zeros✔ Used in performance-heavy programs
print(np.arange(5))
print(np.arange(2, 10))
print(np.linspace(0, 10, 5))
print(np.eye()) #creates identitymatrix
print(np.full(2,5)) #Creates array filled with specific value
