import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5,5,100)

relu = np.maximum(0,x)

plt.plot(x,relu)

plt.title("ReLU")

plt.grid(True)

plt.show()