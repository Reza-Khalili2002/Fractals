import numpy as np
import matplotlib.pyplot as plt


def julia_set(c):
    width, height = 800, 800
    esc_radius = 2
    max_itr = 100
    x_min, y_min, x_max, y_max = -2, -2, 2, 2
    Z = np.zeros((height, width))

    for i in range(height):
        for j in range(width):
            x = x_min + ((x_max - x_min) * j / width)
            y = y_min + ((y_max - y_min) * i / height)
            z = x + 1j * y
            count = 0
            while abs(z) < esc_radius and count < max_itr:
                z = z ** 2 + c
                count += 1

            Z[i, j] = count

    plt.figure(figsize=(6, 6))
    plt.imshow(Z, cmap='inferno', extent=(-1, 1, -1, 1))
    plt.title(f"c = {c}   &   max_itr = {max_itr} ")
    plt.axis('off')
    plt.show()


x = -0.8987
y = -0.2489
c = x + (1j * y)
julia_set(c)
