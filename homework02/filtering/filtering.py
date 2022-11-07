"""Module providing filter functionality"""
import numpy as np


def apply_filter(image: np.array, kernel: np.array) -> np.array:
    """ Apply given filter on image """
    assert image.ndim in [2, 3]
    assert kernel.ndim == 2
    assert kernel.shape[0] == kernel.shape[1]
    x = len(kernel) // 2
    kernel2 = kernel
    if kernel.shape[0] % 2 == 0:
        kernel2 = np.zeros((kernel.shape[0] + 1, kernel.shape[1] + 1), dtype=float)
        kernel2[0:kernel.shape[0], 0:kernel.shape[1]] = kernel
    if image.ndim == 2:
        size = (image.shape[0] + len(kernel2) - 1, image.shape[1] + len(kernel2) - 1)
    else:
        size = (image.shape[0] + len(kernel2) - 1, image.shape[1] + len(kernel2) - 1, image.ndim)
    pic = np.zeros(size, dtype=float)
    pic[x:pic.shape[0] - x, x:pic.shape[1] - x] = image
    result = np.zeros((image.shape), dtype=float)
    for i in range(0, pic.shape[0] - 2 * x):
        for j in range(0, pic.shape[1] - 2 * x):
            if pic.ndim == 3:
                for k in range(pic.shape[2]):
                    result[i][j][k] = np.sum(kernel2 * pic[i:i + 2 * x + 1, j:j + 2 * x + 1, k])
                    if result[i][j][k] > 255:
                        result[i][j][k] = 255
                    elif result[i][j][k] < 0:
                        result[i][j][k] = 0
            else:
                result[i][j] = np.sum(kernel2 * pic[i:i + 2 * x + 1, j:j + 2 * x + 1])
                if result[i][j] > 255:
                    result[i][j] = 255
                elif result[i][j] < 0:
                    result[i][j] = 0
    return result.astype(dtype=np.uint8)
