import cv2
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread("C:\Projects\Conda\dog_copy.jpg")

bright = cv2.convertScaleAbs(
    image,
    alpha=1,
    beta=40
)

plt.imshow(bright)
plt.axis("off")
plt.show()

dark = cv2.convertScaleAbs(
    image,
    alpha=1,
    beta=-40
)

plt.imshow(dark)
plt.axis("off")
plt.show()

contrast = cv2.convertScaleAbs(
    image,
    alpha=1.5,
    beta=0
)
plt.imshow(contrast)
plt.axis("off")
plt.show()