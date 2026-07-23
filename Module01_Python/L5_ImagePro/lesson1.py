import cv2
import matplotlib.pyplot as plt

image = cv2.imread("C:\Projects\Conda\dog_copy.jpg")
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# plt.imshow(image)
# plt.axis("off")
# plt.show()

# resized = cv2.resize(image, (224,224))

# plt.imshow(resized)
# plt.axis("off")
# plt.show()

# gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)

# plt.imshow(gray, cmap="gray")
# plt.axis("off")
# plt.show()

# blur = cv2.blur(image, (5,5))
# plt.imshow(blur)
# plt.axis("off")
# plt.show()

# gaussian = cv2.GaussianBlur(
#     image,
#     (5,5),
#     0
# )

# plt.imshow(gaussian)
# plt.axis("off")
# plt.show()

# median = cv2.medianBlur(image,5)
# plt.imshow(median)
# plt.axis("off")
# plt.show()

bilateral = cv2.bilateralFilter(
    image,
    9,
    75,
    75
)

plt.imshow(bilateral)
plt.axis("off")
plt.show()
