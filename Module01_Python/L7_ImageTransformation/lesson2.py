import cv2
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread("C:\Projects\Conda\dog_copy.jpg")
matrix = np.float32([
    [1,0,50],
    [0,1,20]
])
plt.imshow(matrix)
plt.axis("off")
plt.show()

translated = cv2.warpAffine(
    image,
    matrix,
    (image.shape[1], image.shape[0])
)

plt.imshow(translated)
plt.axis("off")
plt.show()