import matplotlib.pyplot as plt
from random import randint


def f1(x, y):
    a1 = 0
    b1 = 0
    c1 = 0
    d1 = 0.17
    e1 = 0
    f1 = 0
    xx = (a1 * x) + (b1 * y) + e1
    yy = (c1 * x) + (d1 * y) + f1

    return xx, yy


def f2(x, y):
    a2 = 0.85
    b2 = 0.04
    c2 = -0.04
    d2 = 0.85
    e2 = 0
    f2 = 1.5
    xx = (a2 * x) + (b2 * y) + e2
    yy = (c2 * x) + (d2 * y) + f2
    return xx, yy


def f3(x, y):
    a3 = 0.2
    b3 = -0.26
    c3 = 0.23
    d3 = 0.22
    e3 = 0
    f3 = 1.5
    xx = (a3 * x) + (b3 * y) + e3
    yy = (c3 * x) + (d3 * y) + f3
    return xx, yy


def f4(x, y):
    a4 = -0.15
    b4 = 0.28
    c4 = 0.26
    d4 = 0.24
    e4 = 0
    f4 = 0.44
    xx = (a4 * x) + (b4 * y) + e4
    yy = (c4 * x) + (d4 * y) + f4
    return xx, yy


num = 0
number_of_points = int(input("Enter an integer value for number of points: "))
x = [0]
y = [0]

for i in range(number_of_points):

    z = randint(1, 100)

    if z == 1:
        xx, yy = f1(x[num], y[num])
        x.append(xx)
        y.append(yy)

    if 2 <= z <= 86:
        xx, yy = f2(x[num], y[num])
        x.append(xx)
        y.append(yy)

    if 87 <= z <= 93:
        xx, yy = f3(x[num], y[num])
        x.append(xx)
        y.append(yy)

    if 94 <= z <= 100:
        xx, yy = f4(x[num], y[num])
        x.append(xx)
        y.append(yy)

    num += 1

colors = []

for i in range(number_of_points + 1):
    if i % 3 == 0:
        colors.append('yellow')
    else:
        colors.append('darkgreen')

plt.figure(figsize=(4, 7))
plt.scatter(x, y, s=0.05, c=colors)
plt.title(f"Fern Leaf - number of points: {number_of_points}")
plt.show()

