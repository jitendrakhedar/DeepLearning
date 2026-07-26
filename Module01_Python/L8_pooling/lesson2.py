import numpy as np

def max_pool(image, pool_size=2):

    h, w = image.shape

    output = np.zeros((h//2, w//2))

    for i in range(0, h, pool_size):
        for j in range(0, w, pool_size):

            region = image[i:i+pool_size,
                           j:j+pool_size]

            output[i//2, j//2] = np.max(region)

    return output