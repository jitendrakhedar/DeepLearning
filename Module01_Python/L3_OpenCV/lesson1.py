import cv2
import numpy as np
import matplotlib.pyplot as plt

# image = np.array([
#     [10,20,30],
#     [40,50,60],
#     [70,80,90]
# ])

image = cv2.imread("C:\Projects\Conda\Module01_Python\OpenCV\Images\Dog.jpg")
# print(image.shape)
print(image.shape)

# cv2.line(
#     image,
#     (50,50),
#     (300,300),
#     (0,255,0),
#     3
# )

# cv2.rectangle(
#     image,
#     (100,100),
#     (400,300),
#     (255,0,0),
#     3
# )

# cv2.circle(
#     image,
#     (250,250),
#     80,
#     (0,0,255),
#     3
# )

# cv2.putText(
#     image,
#     text="Hello World!",
#     org=(100, 200),
#     fontFace=cv2.FONT_HERSHEY_SIMPLEX,
#     fontScale=1.5,
#     color=(255, 0, 0),
#     thickness=2,
#     lineType=cv2.LINE_AA
# )

# # image[100,150] = [255,255,255]
# cv2.imshow("Dog Image", image)

# face = image[100:400,150:450]
# plt.imshow(cv2.cvtColor(face, cv2.COLOR_BGR2RGB))
# plt.axis("off")
# plt.show()

# small = cv2.resize(
#     image,
#     (300,300)
# )
# cv2.imshow("Dog Small Image", small)

# rotated = cv2.rotate(
#     image,
#     cv2.ROTATE_180
# )
# cv2.imshow("Dog Rotated Image", rotated)

# flip = cv2.flip(image,-1)
# cv2.imshow("Dog flip Image", flip)

# Split Channels
b,g,r = cv2.split(image)

plt.imshow(b, cmap="gray")
plt.title("Blue Channel")
plt.axis("off")
plt.show()

plt.imshow(g, cmap="gray")
plt.title("green Channel")
plt.axis("off")
plt.show()

plt.imshow(r, cmap="gray")
plt.title("red Channel")
plt.axis("off")
plt.show()

merged = cv2.merge((b,g,r))
cv2.imshow("Merged Image", merged)


cv2.waitKey(0)
cv2.destroyAllWindows()
