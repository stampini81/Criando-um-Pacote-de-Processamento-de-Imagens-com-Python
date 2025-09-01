from pathlib import Path
from typing import List
import cv2
import numpy as np

# Funções de Entrada/Saída

def load_image(path: str):
    """Carrega uma imagem em BGR (OpenCV) e converte para RGB."""
    img = cv2.imread(path, cv2.IMREAD_COLOR)
    if img is None:
        raise FileNotFoundError(f"Imagem não encontrada: {path}")
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    return img


def save_image(path: str, image) -> None:
    """Salva uma imagem (RGB) convertendo de volta para BGR."""
    path_out = Path(path)
    path_out.parent.mkdir(parents=True, exist_ok=True)
    img_bgr = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
    cv2.imwrite(str(path_out), img_bgr)


def load_images_from_folder(folder: str, patterns=("*.jpg", "*.png", "*.jpeg")) -> List:
    """Carrega todas as imagens do diretório que correspondem aos padrões.
    Retorna lista de arrays numpy.
    """
    images = []
    p = Path(folder)
    if not p.exists():
        raise FileNotFoundError(f"Pasta não encontrada: {folder}")
    for pattern in patterns:
        for file in p.glob(pattern):
            try:
                images.append(load_image(str(file)))
            except Exception:
                pass
    return images
