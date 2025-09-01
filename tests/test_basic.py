import numpy as np
from image_processing.processing import resize, to_gray


def test_resize_shape():
    import cv2

    img = np.zeros((100, 200, 3), dtype=np.uint8)
    out = resize(img, (50, 50))
    assert out.shape == (50, 50, 3)


def test_to_gray_dims():
    img = np.zeros((20, 30, 3), dtype=np.uint8)
    gray = to_gray(img)
    assert gray.shape == (20, 30)
