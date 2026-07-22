import numpy as np
import matplotlib.pyplot as plt

a = np.array([10,20,30,40])

# b = np.random.rand(3,3)
# print(b)
# print(b.min())
# print(b.max())
# print(b.mean())

# img = np.zeros((256,256), dtype=np.uint8)
# print(img)

# x = [1,2,3,4,5]
# y = [2,4,6,8,10]
# plt.plot(x,y, marker="o",linestyle=":")
# plt.xlabel("X Axis")
# plt.ylabel("Y Axis")
# plt.title("First Graph")
# plt.show()

# x=[1,2,3,4,5]
# y1=[1,4,9,16,25]
# y2=[1,2,3,4,5]
# plt.plot(x,y1,label="Square")
# plt.plot(x,y2,label="Linear")
# plt.xlabel("X Axis")
# plt.ylabel("Y Axis")
# plt.legend()
# plt.show()

x=[2,5,6,8]
y=[3,7,5,10]
# plt.scatter(x,y, label="Dotted")
# plt.xlabel("X Axis")
# plt.ylabel("Y Axis")
# plt.legend()
# plt.show()

# subjects=["Python","DL","CV"]
# marks=[80,95,90]
# plt.bar(subjects,marks)
# plt.show()


# data=np.random.randn(1000)
# plt.hist(data)
# plt.show()

# img=np.zeros((256,256)) # Blank
# img=np.ones((256,256)) 
# plt.imshow(img, cmap="gray")
# plt.show()

# img=np.zeros((256,256))
# img[80:180,80:180]=255
# plt.imshow(img,cmap="gray")
# plt.show()

# img=np.random.randint(
# 0,
# 256,
# (256,256)
# )
img=np.random.randint(
0,
256,
(256,256,3),
dtype=np.uint8
)
plt.imshow(img,cmap="gray")
plt.show()
plt.savefig("image.png")
plt.close()
