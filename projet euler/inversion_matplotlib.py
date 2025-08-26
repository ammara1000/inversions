import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
import math
import numpy
import calc

C = (0,1)
r = 2
def my_func(point):
    return calc.invert(C,r,tuple(point))
    #return (point[0]*2,point[1]*2)
# Étape 1 : Créer une grille
x = np.linspace(0, 10, 100)
y = x * 0 + 1
line, = plt.plot(x, y)
# Get the data from the Line2D object

# Cercle
angle = np.linspace(0,math.pi*2,400)
x = np.cos(angle)*r+C[0]
y = np.sin(angle)*r+C[1]
cercle, = plt.plot(x,y)
centre_plot, = plt.plot((C[0],),(C[1],))

data = line.get_data()
arr = numpy.array(data).T

new_data = [my_func(point) for point in arr]
new_data = numpy.array([point for point in arr if point is not None]).T
plt.plot(*new_data)

plt.axhline(0, color='black', lw=0.5)
plt.axvline(0, color='black', lw=0.5)
plt.grid(True)
plt.gca().set_aspect('equal', adjustable='box')
plt.gca().set_xlabel('x')
plt.gca().set_ylabel('y')


plt.show()
#print("X data:", x_data)
#print("Y data:", y_data)

