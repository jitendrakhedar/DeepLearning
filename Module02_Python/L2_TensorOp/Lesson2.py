import torch

x = torch.tensor([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

# print(x)
# print(x[0,0])
# print(x[-1,-1])

# print(x[0])
# print(x[:,0])
# print(x[:,1:])


a = torch.tensor([1,2,3])
b = torch.tensor([4,5,6])
print(a+b)

A = torch.tensor([
    [1,2],
    [3,4]
])
B = torch.tensor([
    [5,6],
    [7,8]
])
C = torch.matmul(A,B)
print(C)

# x = torch.arange(12)
# print(x)

# x = x.reshape(3,4)
# print(x)

# x = torch.rand(3,4)
# print(x)
# print(x.shape)

# y = x.flatten()
# print(y.shape)

# x = torch.tensor([1,2,3])
# print(x.shape)
# x = x.unsqueeze(0)
# print(x.shape)

x = torch.tensor([1,2,3])
print(x+5)