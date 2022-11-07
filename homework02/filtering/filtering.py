"""Module providing filter functionality"""
import numpy as np


def apply_filter(image: np.array, kernel: np.array) -> np.array:
    """ Apply given filter on image """
    assert image.ndim in [2, 3]
    assert kernel.ndim == 2
    assert kernel.shape[0] == kernel.shape[1]
    
    x = len(kernel) // 2
    if image.ndim == 2:
        size = (image.shape[0] + len(kernel) - 1, image.shape[1] + len(kernel) - 1)
    else:
        size = (image.shape[0] + len(kernel) - 1, image.shape[1] + len(kernel) - 1, image.ndim)
    pic = np.zeros(size, dtype=float)
    pic[x:pic.shape[0] - x, x:pic.shape[1] - x] = image
    result = np.zeros((image.shape), dtype=float)
    for i in range(0, pic.shape[0] - 2 * x):
        for j in range(0, pic.shape[1] - 2 * x):
            if pic.ndim == 3:
                for k in range(pic.shape[2]):
                    result[i][j][k] = np.sum(kernel * pic[i:i + 2 * x + 1, j:j + 2 * x + 1, k])
            else:
                result[i][j] = np.sum(kernel * pic[i:i + 2 * x + 1, j:j + 2 * x + 1])
    result = (result - np.min(result)) / (np.max(result - np.min(result))) * 255
    return result.astype(dtype=np.uint8)
