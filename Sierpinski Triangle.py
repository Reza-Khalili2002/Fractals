import math as m
import matplotlib.pyplot as plt


x = 0
y = 0
length = 1
itr = int(input("Enter an integer value for iteration: "))


def triangle(x, y, length):

    h = (m.sqrt(3) / 2) * length
    p1 = (x, y)
    p2 = (x + length, y)
    p3 = (x + length / 2, y + h)

    return [p1, p2, p3]


def sierpinski_triangle(x, y, length, itr):

    sizes = [length]
    positions = [(x, y)]

    for i in range(itr):
        new_size = []
        new_position = []

        for j in range(len(sizes)):
            x0, y0 = positions[j]
            l0 = sizes[j]

            half_l = l0 / 2

            new_size.append(half_l)
            new_size.append(half_l)
            new_size.append(half_l)

            new_position.append((x0, y0))
            new_position.append((x0 + half_l, y0))
            new_position.append((x0 + half_l / 2, y0 + (m.sqrt(3) / 2) * half_l))

        sizes = new_size
        positions = new_position

    return positions, sizes


positions, sizes = sierpinski_triangle(x, y, length, itr)

plt.figure(figsize=(5, 5 * (m.sqrt(3) / 2)))

for i in range(len(positions)):
    ps = positions[i]
    sz = sizes[i]
    tri = triangle(ps[0], ps[1], sz)

    x_coords = []
    y_coords = []

    for j in range(len(tri)):
        p = tri[j]
        x_coords.append(p[0])
        y_coords.append(p[1])

    plt.fill(x_coords, y_coords, 'black')

plt.title(f"Sierpinski Triangle - Iteration {itr}")
plt.show()

