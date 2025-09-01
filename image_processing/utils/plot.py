from typing import List
import matplotlib.pyplot as plt
import numpy as np


def show_image(img, title: str = None, ax=None):
    """Mostra uma imagem RGB."""
    if ax is None:
        _, ax = plt.subplots()
    ax.imshow(img)
    ax.axis("off")
    if title:
        ax.set_title(title)
    plt.show(block=False)
    return ax


def show_images_grid(images: List, titles: List[str] = None, cols: int = 3, figsize=(12, 6)):
    """Mostra uma grade de imagens."""
    n = len(images)
    rows = (n + cols - 1) // cols
    fig, axes = plt.subplots(rows, cols, figsize=figsize)
    axes = np.array(axes).reshape(rows, cols)
    for i, ax in enumerate(axes.flatten()):
        if i < n:
            show_image(images[i], title=titles[i] if titles and i < len(titles) else None, ax=ax)
        else:
            ax.axis("off")
    plt.tight_layout()
    return fig, axes
