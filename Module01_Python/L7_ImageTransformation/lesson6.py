import cv2
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread("C:\Projects\Conda\dog_copy.jpg", 0)

# kernel = np.array([
#     [-1,-1,-1],
#     [-1,8,-1],
#     [-1,-1,-1]
# ])

# Sharpen
# kernel = np.array([
# [0,-1,0],
# [-1,5,-1],
# [0,-1,0]
# ])

# Emboss
kernel = np.array([
[-2,-1,0],
[-1,1,1],
[0,1,2]
])

output = cv2.filter2D(image,-1,kernel)

plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.imshow(image,cmap="gray")
plt.title("Original")
plt.axis("off")

plt.subplot(1,2,2)
plt.imshow(output,cmap="gray")
plt.title("Edge Detection")
plt.axis("off")

plt.show()