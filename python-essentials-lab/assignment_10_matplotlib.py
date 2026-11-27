# Assignment 10 - Matplotlib plots (CO5)
import matplotlib.pyplot as plt

x = [0, 1, 2, 3, 4, 5]
y = [0, 1, 4, 9, 16, 25]

plt.figure()
plt.plot(x, y, marker="o")
plt.title("Line Plot")
plt.xlabel("X")
plt.ylabel("Y")

plt.figure()
plt.scatter(x, y)
plt.title("Scatter Plot")
plt.xlabel("X")
plt.ylabel("Y")

plt.figure()
plt.boxplot(y)
plt.title("Box Plot")
plt.ylabel("Values")

plt.figure()
plt.bar(x, y)
plt.title("Bar Chart")
plt.xlabel("X")
plt.ylabel("Y")

plt.figure()
plt.pie([40, 30, 20, 10], labels=["A", "B", "C", "D"], autopct="%1.1f%%")
plt.title("Pie Chart")
plt.show()
