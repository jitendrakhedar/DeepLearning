import numpy as np

x = np.array([-3,-2,-1,0,1,2,3])

sigmoid = 1/(1+np.exp(-x))

print(sigmoid)


