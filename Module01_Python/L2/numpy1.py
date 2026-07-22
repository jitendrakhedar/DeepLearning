import numpy as np

a = np.array([10,20,30,40])

print(a)
print(type(a))

matrix = np.array([
    [1,2,3],
    [4,5,6]
])

print(matrix)

cube = np.array([
    [
        [1,2],
        [3,4]
    ],
    [
        [5,6],
        [7,8]
    ]
])

print(cube)

a = np.array([1,2,3])

print(a.ndim)

b = np.array([
    [1,2],
    [3,4]
])

print(b.ndim)

print(b.shape)
print(b.size)
print(b.dtype)

img = np.zeros((224,224,3))

print(img.shape)

print(np.zeros((3,4)))

print(np.ones((2,5)))

print(np.eye(4))

print(np.arange(1,11))

print(np.arange(2,21,2))

print(np.linspace(0,1,5))

a = np.arange(1,13)
b = a.reshape(3,4)

print(b)