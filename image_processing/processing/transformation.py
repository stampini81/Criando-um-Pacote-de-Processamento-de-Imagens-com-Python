import cv2
import numpy as np
from typing import Tuple


def resize(img, size: Tuple[int, int]):
    """Redimensiona a imagem para (largura, altura)."""
    return cv2.resize(img, size)


def rotate(img, angle: float, scale: float = 1.0):
    """Rotaciona a imagem pelo centro."""
    (h, w) = img.shape[:2]
    center = (w // 2, h // 2)
    M = cv2.getRotationMatrix2D(center, angle, scale)
    return cv2.warpAffine(img, M, (w, h))


def flip(img, mode: str = "horizontal"):
    """Espelha a imagem. mode: horizontal|vertical|both"""
    code = 1 if mode == "horizontal" else 0 if mode == "vertical" else -1
    return cv2.flip(img, code)


def to_gray(img):
    """Converte RGB para grayscale e retorna imagem 2D."""
    return cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
