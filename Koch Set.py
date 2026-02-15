import math as m
import matplotlib.pyplot as plt


x1 = 0
x2 = 1
y1 = 0
y2 = 0
itr = int(input("Enter an integer value for iteration: "))

p1 = (x1, y1)
p2 = (x2, y2)


def koch(itr, p1, p2):
    if itr == 0:
        return [p1, p2]

    (x1, y1) = p1
    (x2, y2) = p2

    lx = (x2 - x1) / 3
    ly = (y2 - y1) / 3
    pa = (x1 + lx, y1 + ly)
    pb = (x2 - lx, y2 - ly)

    pCx = ((pa[0] + pb[0]) / 2) - ((m.sqrt(3) / 2) * (pb[1] - pa[1]))
    pCy = ((pa[1] + pb[1]) / 2) + ((m.sqrt(3) / 2) * (pb[0] - pa[0]))
    pC = (pCx, pCy)

    points = (koch(itr - 1, p1, pa) +
              koch(itr - 1, pa, pC) +
              koch(itr - 1, pC, pb) +
              koch(itr - 1, pb, p2))

    return points


points = koch(itr, p1, p2)


def rmv_dup(points):
    seen = set()
    unique_points = []
    for point in points:
        if point not in seen:
            seen.add(point)
            unique_points.append(point)
    return unique_points


new_points = rmv_dup(points)
X, Y = zip(*new_points)
plt.figure(figsize=(9, 3))
plt.plot(X, Y)
plt.title(f"Koch Set - Iteration {itr}")
plt.show()
