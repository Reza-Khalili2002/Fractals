import matplotlib.pyplot as plt
import numpy as np
import math as m

x0 = 0
y0 = 0
x1 = 0
y1 = 1

itr = int(input("Enter an integer value for iteration: "))

theta = np.pi / 2

x = [x0, x1]
y = [y0, y1]

for i in range(itr):
    j = len(x)
    for k in range(j - 1, -1, -1):
        x_prime = x[j - 1] + ((x[k] - x[j - 1]) * (np.cos(theta))) - ((y[k] - y[j - 1]) * (np.sin(theta)))
        y_prime = y[j - 1] + ((x[k] - x[j - 1]) * (np.sin(theta))) + ((y[k] - y[j - 1]) * (np.cos(theta)))

        x.append(x_prime)
        y.append(y_prime)

k = len(x)

xx = []
yy = []

for i in range(k):
    xx.append((1 / m.sqrt((x[k - 1] ** 2) + (y[k - 1] ** 2))) * x[i])
    yy.append((1 / m.sqrt((x[k - 1] ** 2) + (y[k - 1] ** 2))) * y[i])

xxx = []
yyy = []

if itr == 0:
    theta2 = m.pi /2
    plt.plot([0, 0], [0, 1], color='black')
    plt.title(f"Highway Dragon - Iteration {itr}")
    plt.show()

else:
    theta2 = (m.atan(y[k - 1] / x[k - 1]))

    if theta2 > 0 and theta2 > m.pi:
        theta2 -= m.pi

    if theta2 < 0 and theta2 < m.pi:
        theta2 += m.pi

    print(theta2)

    for i in range(k):
        xxx.append((m.cos(-theta2) * xx[i]) - (m.sin(-theta2) * yy[i]))
        yyy.append((m.sin(-theta2) * xx[i]) + (m.cos(-theta2) * yy[i]))

    xxxx = []
    yyyy = []

    if round(xxx[k - 1]) == -1 and round(yyy[k - 1]) == 0:
        for i in range(k):
            xxxx.append((m.cos(m.pi) * xxx[i]) - (m.sin(m.pi) * yyy[i]))
            yyyy.append((m.sin(m.pi) * xxx[i]) + (m.cos(m.pi) * yyy[i]))

        plt.plot(xxxx, yyyy, color='black')
        plt.title(f"Highway Dragon - Iteration {itr}")
        plt.show()
    else:
        plt.plot(xxx, yyy, color='black')
        plt.title(f"Highway Dragon - Iteration {itr}")
        plt.show()


