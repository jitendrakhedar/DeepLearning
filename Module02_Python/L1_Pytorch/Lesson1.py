import torch

# print(torch.__version__)
# print(torch.cuda.is_available())

x = torch.tensor([1,2,3])

print(x)
print(type(x))
print(x.shape)

x = torch.tensor([
    [1,2,3],
    [4,5,6]
])

print(x)
print(type(x))
print(x.shape)

x = torch.zeros(3,4)
print(x)

x = torch.ones(2,5)
print(x)

x = torch.rand(3,3)
print(x)

x = torch.randint(0,10,(3,3))
print(x)

x = torch.tensor([1,2,3])
print(x.dtype)

x = torch.tensor([1.,2.,3.])
print(x.dtype)

x = torch.rand(4,5)
print(x.shape)

print(x.size())

print(x.ndim)
print(x.numel())