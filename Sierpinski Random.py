import matplotlib.pyplot as plt
import numpy as np
import random

x = random.uniform(0, 1)
y = random.uniform(0, 1)
l = 1
n = int(input("Enter an integer value for number of points: "))


def f1(x, y):
    x = x / 2
    y = y / 2
    return x, y


def f2(x, y):
    x = (x / 2) + (l / 4)
    y = (y / 2) + (np.sqrt(3) / 2) * l/2
    return x, y


def f3(x, y):
    x = (x / 2) + l/2
    y = (y / 2)
    return x, y


def sierpinski_random(x, y, iteration):
    xx = []
    yy = []
    for i in range(iteration):
        r = random.randint(1, 3)
        if r == 1:
            x, y = f1(x, y)
        if r == 2:
            x, y = f2(x, y)
        if r == 3:
            x, y = f3(x, y)
        xx.append(x)
        yy.append(y)
    return xx, yy


x_points, y_points = sierpinski_random(x, y, n)

plt.scatter(x_points, y_points, s=0.1, color='black')
plt.axis("equal")
plt.title(f"Sierpinski Triangle (Random Method) - number of points: {n}")
plt.show()
