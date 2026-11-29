
import matplotlib.pyplot as plt
import numpy as np
import random

x = np.random.normal(50, 5, 100)
print(x)
plt.hist(x)
plt.show()

x = np.array(["India", "China", "USA", "Indonesia", "Pakistan"])
y = np.array([17.8, 17.0, 4.2, 3.5, 3.1])
x1 = np.array(["France", "Spain", "USA", "Turkey", "Italy"])
y1 = np.array([102.0, 96.8, 68.3, 62.0, 61.3])

plt.subplot(2, 2, 1)
plt.bar(x, y)
plt.subplot(2, 2, 2)
plt.bar(x1, y)
plt.subplot(2, 2, 3)
plt.bar(x, y1)
plt.subplot(2, 2, 4)
plt.bar(x1, y1)
plt.show()
