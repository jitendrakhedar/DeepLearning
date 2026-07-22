import numpy as np

a = np.array([10,20,30,40])

print(a[0])
print(a[2])
print(a[1:3])

m = np.array([
    [10,20],
    [30,40]
])
print(m[0,1])

a = np.array([1,2,3])
b = np.array([4,5,6])
print(a+b)
print(a*b)
print(a*10)

print(a.mean())
print(a.min())
print(a.max())
print(a.sum())