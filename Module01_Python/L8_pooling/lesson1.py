import cv2
import matplotlib.pyplot as plt

image = cv2.imread("C:\Projects\Conda\dog_copy.jpg")
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

horizontal = cv2.flip(image, 1)

# plt.imshow(horizontal)
# plt.axis("off")
# plt.show()

# vertical = cv2.flip(image, 0)
# plt.imshow(vertical)
# plt.axis("off")
# plt.show()

matrix = cv2.getRotationMatrix2D(
    center=(image.shape[1]/2, image.shape[0]/2),
    angle=30,
    scale=1
)
plt.imshow(matrix)
plt.axis("off")
plt.show()

rotated = cv2.warpAffine(
    image,
    matrix,
    (image.shape[1], image.shape[0])
)
plt.imshow(rotated)
plt.axis("off")
plt.show()

scaled = cv2.resize(
    image,
    None,
    fx=1.5,
    fy=1.5
)
plt.imshow(scaled)
plt.axis("off")
plt.show()

crop = image[
    100:400,
    150:450
]
plt.imshow(crop)
plt.axis("off")
plt.show()

cv2.waitKey(0)
cv2.destroyAllWindows()