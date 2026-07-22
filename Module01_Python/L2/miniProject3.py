import numpy as np
import matplotlib.pyplot as plt

img = np.zeros((512,512))
plt.figure(figsize=(6, 6))
plt.imshow(img, cmap='gray', vmin=0, vmax=255)
plt.axis('off')
plt.tight_layout()
plt.show()