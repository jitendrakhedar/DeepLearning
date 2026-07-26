import cv2
import numpy as np
import matplotlib.pyplot as plt
import albumentations as A
image = cv2.imread("C:\Projects\Conda\dog_copy.jpg")

transform = A.Compose([
    A.HorizontalFlip(p=0.5),
    A.Rotate(limit=30, p=0.5),
    A.RandomBrightnessContrast(p=0.5),
])

plt.imshow(transform)
plt.axis("off")
plt.show()