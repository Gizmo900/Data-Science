


# This program creates three NumPy arrays and displays:
# - ndim: the number of dimensions.
# shape: the size of each dimension.
# - The numbers stored in each array.
# What is array? An array stores several values together under one name.


import numpy as np

array1 = np.array([4, 6, 8, 3, 2, 1])
print("Array 1: A list of numbers")
print("Number of dimensions:", array1.ndim)
print("Shape:", array1.shape)
print("Contents:")
print(array1)
print()

array2 = np.array([[4, 6, 8], [3, 2, 1]])
print("Array 2: A table of numbers")
print("Number of dimensions:", array2.ndim)
print("Shape:", array2.shape)
print("Contents:")
print(array2)
print()

array3 = np.array([[[4, 6, 8], [3, 2, 1]], [[7, 5, 9], [0, 11, 12]]])
print("Array 3: A stack of tables")
print("Number of dimensions:", array3.ndim)
print("Shape:", array3.shape)
print("Contents:")
print(array3)
print()

array4 = np.reshape(array3, (6, 2, 1))
print("Array 4: Reshaped array3 into a different shape")
print("Number of dimensions:", array4.ndim)
print("Shape:", array4.shape)
print("Contents:")
print(array4)
print()


array5 = np.reshape(array3, (4, 3))
print("Array 5: Reshaped array3 into a different shape")
print("Number of dimensions:", array5.ndim)
print("Shape:", array5.shape)
print("Contents:")
print(array5)
print()
