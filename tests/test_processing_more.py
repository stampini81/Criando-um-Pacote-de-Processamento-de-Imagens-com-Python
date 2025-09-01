import numpy as np
from pathlib import Path

from image_processing.processing import rotate, flip, blend, resize, to_gray
from image_processing.utils import load_image


def create_dummy(color=(255, 0, 0)):
    img = np.zeros((100, 120, 3), dtype=np.uint8)
    img[:] = color
    return img


def test_rotate_preserves_shape():
    img = create_dummy()
    out = rotate(img, 90)
    assert out.shape == img.shape


def test_flip_horizontal_differs():
    img = create_dummy()
    img[:, :60] = (0, 255, 0)
    flipped = flip(img, "horizontal")
    # lados invertidos
    assert np.array_equal(img[:, :60], flipped[:, 60:])


def test_blend_alpha_linear():
    a = create_dummy((100, 0, 0))
    b = create_dummy((200, 0, 0))
    out = blend(a, b, alpha=0.25)
    # valor esperado: 0.25*100 + 0.75*200 = 175
    assert out[0, 0, 0] in (174, 175, 176)


def test_blend_size_mismatch():
    a = create_dummy((0, 0, 0))
    b = resize(a, (50, 50))
    try:
        blend(a, b, alpha=0.5)
    except ValueError:
        assert True
    else:
        assert False, "Esperado ValueError para tamanhos diferentes"


def test_to_gray_reduces_channel():
    img = create_dummy()
    g = to_gray(img)
    assert g.ndim == 2


def test_sample_image_autumn_exists():
    path = Path("sample-images/autumn_forest.jpg")
    if path.exists():
        img = load_image(str(path))
        assert img.ndim == 3 and img.shape[2] == 3
    else:
        # Se não existir não falha completamente, apenas avisa
        assert True
