import numpy as np
import matplotlib.pyplot as plt

# Initialize a light gray canvas (460x460 pixels)
img = np.full((460, 460, 3), 220, dtype=np.uint8)

# Configuration
# sq_size = 10  # Size of each chess square
# offset = 8   # Margin from the edge

# for row in range(8):
#     for col in range(8):
#         # Calculate slicing boundaries for each square
#         y_start = offset + (row * sq_size)
#         y_end = y_start + sq_size
#         x_start = offset + (col * sq_size)
#         x_end = x_start + sq_size
        
#         # If row and col are both even or both odd, make it white. Otherwise, black.
#         if (row + col) % 2 == 0:
#             img[y_start:y_end, x_start:x_end] = [255, 255, 255] # White
#         else:
#             img[y_start:y_end, x_start:x_end] = [0, 0, 0]       # Black

# # Display the board
# plt.imshow(img)
# plt.axis('off')
# plt.show()

arr = np.linspace(0, 10, num=5, endpoint=False)
print(arr)