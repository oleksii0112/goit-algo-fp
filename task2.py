import matplotlib.pyplot as plt
import numpy as np

def draw_branch(x, y, length, angle, depth):
    if depth == 0:
        return
    x_end = x + length * np.cos(np.radians(angle))
    y_end = y + length * np.sin(np.radians(angle))
    plt.plot([x, x_end], [y, y_end], color='brown', linewidth=0.8)
    new_length = length * 0.8
    draw_branch(x_end, y_end, new_length, angle + 45, depth - 1)
    draw_branch(x_end, y_end, new_length, angle - 45, depth - 1)

plt.figure(figsize=(8, 8))
plt.axis('off')

depth = int(input("Введіть рівень рекурсії(8 як на завданні): "))
length = 150

draw_branch(0, -150, length, 90, depth)
plt.show()