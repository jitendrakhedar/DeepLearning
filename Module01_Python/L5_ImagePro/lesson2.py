import cv2
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread("C:\Projects\Conda\dog_copy.jpg")
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

kernel = np.array([
    [0,-1,0],
    [-1,5,-1],
    [0,-1,0]
])

sharp = cv2.filter2D(image,-1,kernel)

plt.imshow(sharp)
plt.axis("off")
plt.show()

ret, binary = cv2.threshold(
    image,
    127,
    255,
    cv2.THRESH_BINARY
)

plt.imshow(binary, cmap="gray")
plt.axis("off")
plt.show()

# adaptive = cv2.adaptiveThreshold(
#     image,
#     255,
#     cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
#     cv2.THRESH_BINARY,
#     11,
#     2
# )

# plt.imshow(adaptive, cmap="gray")
# plt.axis("off")
# plt.show()

plt.hist(image.ravel(), bins=256)
plt.title("Pixel Intensity Histogram")
plt.xlabel("Intensity")
plt.ylabel("Frequency")
plt.show()

normalized = image / 255.0

print(normalized.min())
print(normalized.max())
