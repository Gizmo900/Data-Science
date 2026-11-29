
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

iris = pd.read_csv(r"C:\Users\parsa\OneDrive\Desktop\Jetlearn coding\DataScience\iris.csv")
print(iris.head())
print(iris.info())
sepal_width = iris["sepal_width"]
sepal_length = iris["sepal_length"]
petal_width = iris["petal_width"]
petal_length = iris["petal_length"]
species = iris["species"]
plt.subplot(2, 2, 1)
plt.scatter(sepal_width, species, color = "blue")
plt.title("Sepal Width vs Species")
plt.subplot(2, 2, 2)
plt.scatter(sepal_length, species, color = "red")
plt.title("Sepal Length vs Species")
plt.subplot(2, 2, 3)
plt.scatter(petal_width, species, color = "green")
plt.title("Petal Width vs Species")
plt.subplot(2, 2, 4)
plt.scatter(petal_length, species, color = "orange")
plt.title("Petal Length vs Species")
plt.show()