import torch

# x = torch.rand(5,6,7)
# print(x)
# print(x.shape)
# print(x.ndim)
# print(x.numel())

x = torch.zeros(4,4)
print(x)
x = torch.ones(4,4)
print(x)
x = torch.rand(4,4)
print(x)
x = torch.randint(0,100,(4,4))
print(x)