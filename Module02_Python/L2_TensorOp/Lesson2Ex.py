import torch

x = torch.arange(24)

print("Original:", x)
print("Shape:", x.shape)

x = x.reshape(2,3,4)

print("\nReshaped:")
print(x)
print("Shape:", x.shape)

print("\nFirst block:")
print(x[0])

print("\nLast column of each block:")
print(x[:,:,3])

print("\nFlatten:")
print(x.flatten())