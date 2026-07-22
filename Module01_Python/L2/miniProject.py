import numpy as np
import matplotlib.pyplot as plt

image = np.zeros((300, 300, 3), dtype=np.uint8)

img = np.full((400, 650, 3), 220, dtype=np.uint8)
sq_size = 8  # Size of each square (8*8 pixels)
gap = 20      # Gap between squares horizontally and vertically

# --- DRAW ROW 1 & 3: 12 White Squares ---
# Loop through the columns for 15 squares
for i in range(15):
    x_start = 20 + i * (sq_size + gap)
    x_end = x_start + sq_size
    # Slice Row 1 (Y: 40 to 70) and color it White [255, 255, 255]
    img[40:48, x_start:x_end] = [255, 255, 255]
    # Slice Row 3 (Y: 160 to 190) and color it White [255, 255, 255]
    img[160:168, x_start:x_end] = [255, 255, 255]
# --- DRAW ROW 2 & 4: 12 Black Squares (Centered) ---
# Loop through the columns for 12 squares (shifted right by 50 pixels to center them)
for i in range(12):
    x_start = 20 + i * (sq_size + gap)
    x_end = x_start + sq_size
    # Slice Row 2 (Y: 100 to 130) and color it Black [0, 0, 0]
    img[100:108, x_start:x_end] = [0, 0, 0]
    # Slice Row 4 (Y: 220 to 250) and color it Black [0, 0, 0]
    img[220:228, x_start:x_end] = [0, 0, 0]
# 2. Display the generated pattern
plt.figure(figsize=(8, 5))
plt.imshow(img)
plt.axis('off')
plt.tight_layout()
plt.show()
