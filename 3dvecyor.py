#generating graph

import matplotlib as plt
from mpl_toolkit.mplot3d import Axes3D

fig = plt.figure()
ax = fig.add_subplot(111,projection='3d')

ax.quiver(0, 0, 0, 3, 4, 5)

ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_zlabel('z')

#growth module using functions

import numpy as np
from matplotlib.pyplot as plt

t = np.linspace(0, 10, 100)
p = 25*t**2 + 100

plt.plot(t, p)
plt.xlabel('t(time)')
plt.ylabel('p(value)')
plt.title('growth model: p = 25t^2 + 100')
plt.grid()
plt.show()