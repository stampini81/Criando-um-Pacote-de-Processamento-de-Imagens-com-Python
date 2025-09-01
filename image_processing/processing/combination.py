import cv2
import numpy as np


def blend(img1, img2, alpha: float = 0.5):
    """Combina duas imagens do mesmo tamanho usando alpha blending."""
    if img1.shape != img2.shape:
        raise ValueError("As imagens precisam ter o mesmo tamanho para blend.")
    beta = 1.0 - alpha
    return cv2.addWeighted(img1, alpha, img2, beta, 0.0)
