
#This Python program uses the Matplotlib and NumPy libraries to create and display five different types of graphs:
# a scatter graph, a line graph, a vertical bar graph, a horizontal bar graph and a pie chart.
#  The scatter and line graphs illustrate the relationship between two sets of numerical data, 
# while the bar graphs compare the quantities of five different fruits.
#  The pie chart represents the proportion of each fruit relative to the total, 
# with selected segments separated for emphasis.
#  The program also demonstrates how to customise graphs using colours, markers, line styles,
#  titles, axis labels, gridlines, shadows and legends. 
# Its main purpose is to demonstrate different data visualisation techniques in Python.




# 1. Import Required Libraries
import matplotlib.pyplot as plt
import numpy as np


# 2. Define Numerical Data
x = np.array([4, 8, 9, 12, 5])
y = np.array([2, 6, 7, 10, 4])


# 3. Create a Scatter Graph
plt.scatter(x, y, marker='*', color='green', linestyle='dotted')
plt.title("Scatter Graph")
plt.grid(axis="x")
plt.show()


# 4. Create a Line Graph
plt.plot(x, y, marker='o', color='red', linestyle='dashed')
plt.title("Line Graph")
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.grid()
plt.show()


# 5. Define Categorical Data
x1 = np.array(["mango", "banana", "grapes", "orange", "kiwi"])
y1 = np.array([4, 8, 9, 12, 5])


# 6. Create a Vertical Bar Graph
plt.bar(x1, y1, color='orange', width=0.5)
plt.title("Bar Graph")
plt.show()


# 7. Create a Horizontal Bar Graph
plt.barh(x1, y1, color='blue', height=0.5)
plt.title("Horizontal Bar Graph")
plt.show()


# 8. Create a Pie Chart
explode = [0, 0.2, 0, 0, 0.5]
plt.pie(y1, labels=x1, startangle=0, shadow=True, explode=explode)
plt.title("Pie Chart")
plt.legend()
plt.show()
