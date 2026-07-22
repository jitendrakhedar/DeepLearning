import cv2
import matplotlib.pyplot as plt


image = cv2.imread("C:\Projects\Conda\Module01_Python\OpenCV\Images\Dog.jpg")
# print(image.shape)
print(image.shape)

small = cv2.resize(
    image,
    (630,1300)
)
cv2.imshow("Dog Small Image", small)

gray_image = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
cv2.imshow("Gray Image", gray_image)

cv2.line(
    gray_image,
    (50,50),
    (300,300),
    (0,255,0),
    3
)

cv2.rectangle(
    gray_image,
    (100,100),
    (400,300),
    (255,0,0),
    3
)

cv2.circle(
    gray_image,
    (250,250),
    80,
    (0,0,255),
    3
)

cv2.putText(
    gray_image,
    text="Text on Image!!",
    org=(100, 200),
    fontFace=cv2.FONT_HERSHEY_SIMPLEX,
    fontScale=1.5,
    color=(255, 0, 0),
    thickness=2,
    lineType=cv2.LINE_AA
)

# image[100,150] = [255,255,255]
cv2.imshow("Dog Image with writing", gray_image)

# cropped = image[100:400,150:450]
# plt.imshow(cv2.cvtColor(cropped, cv2.COLOR_BGR2RGB))
# plt.axis("off")
# plt.show()

rotated = cv2.rotate(
    gray_image,
    cv2.ROTATE_90_CLOCKWISE
)
cv2.imshow("Dog Rotated Image", rotated)

flip = cv2.flip(rotated,1)
cv2.imshow("Dog flip Image", flip)

cv2.imwrite('final_output_image.png', flip)

cv2.waitKey(0)
cv2.destroyAllWindows()
