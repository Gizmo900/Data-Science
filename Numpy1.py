
#This program uses NumPy to create three arrays containing numbers, then prints their dimensions, shapes and contents.
#- ndim : tells how many dimensions an array has.
#- shape: tells the size of each dimension.


import numpy as np
array1 = np.array([5, 8, 7, 10, 13, 15])
print(array1.ndim)
print(array1.shape)
array2 = np.array([[5, 8, 7], [10, 13, 15]])
print(array2.ndim)
print(array2.shape)
array3 = np.array([[[5, 8, 7], [10, 13, 15]], [[1, 2, 3], [4, 5, 6]]])
print(array3.ndim)
print(array3.shape)
print(array1)
print("\n")
print(array2)
print("\n")
print(array3)