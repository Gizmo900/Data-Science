
import matplotlib.pyplot as plt
import numpy as np

x = np.array([4, 8, 9, 12, 5])
y = np.array([2, 6, 7, 10, 4])
plt.scatter(x, y, marker = '*', color = 'green', linestyle = 'dotted')
plt.title("scatter graph")
plt.grid(axis = "x")
plt.show()
plt.plot(x, y, marker = 'o', color = 'red', linestyle = 'dashed')
plt.title("line graph")
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.grid()
plt.show()
x1 = np.array(["mango", "banana", "grapes", "orange", "kiwi"])
y1 = np.array([4, 8, 9, 12, 5])
plt.bar(x1, y1, color = 'orange', width = 0.5)
plt.title("bar graph")
plt.show()
plt.barh(x1, y1, color = 'blue', height = 0.5)
plt.title("horizontal bar graph")
plt.show()
explode = [0, 0.2, 0, 0, 0.5]
plt.pie(y1, labels = x1, startangle = 0, shadow = True, explode = explode)
plt.title("pie chart")
plt.legend()
plt.show()
