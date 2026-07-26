import cv2
import numpy as np
import matplotlib.pyplot as plt
image = cv2.imread("C:\Projects\Conda\dog_copy.jpg")

noise = np.random.normal(
    0,
    20,
    image.shape
)

noisy = image + noise

noisy = np.clip(noisy,0,255).astype(np.uint8)

plt.imshow(noisy)
plt.axis("off")
plt.show()

blur = cv2.GaussianBlur(
    image,
    (9,9),
    0
)

plt.imshow(blur)
plt.axis("off")
plt.show()

hsv = cv2.cvtColor(
    image,
    cv2.COLOR_RGB2HSV
)
plt.imshow(hsv)
plt.axis("off")
plt.show()