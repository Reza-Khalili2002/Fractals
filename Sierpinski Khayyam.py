import matplotlib.pyplot as plt


n = int(input("Enter an integer value for the number of rows: "))


def khayyam_triangle(n):

    triangle = [[1]]

    for i in range(1, n):
        row = [1] * (i + 1)

        for j in range(1, i):
            row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]
        triangle.append(row)

    return triangle


triangle = khayyam_triangle(n)

x_coords = []
y_coords = []
colors = []

for i in range(n):

    for j in range(i + 1):
        x = (n - 1 - i) + (2 * j)
        y = n - 1 - i

        x_coords.append(x)
        y_coords.append(y)

        if triangle[i][j] % 2 == 0:
            colors.append('yellow')
        else:
            colors.append('black')


plt.scatter(x_coords, y_coords, c=colors, s=1.5)
plt.title(f"Sierpinski Triangle (Khayyam) - Iteration {n}")
plt.show()
