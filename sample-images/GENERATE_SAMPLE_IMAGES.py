"""Gera imagens de exemplo sintéticas mais agradáveis e coloridas.

Objetivo: ter paisagens variáveis sem depender de download externo
nem de imagens com copyright. As cenas são proceduralmente criadas
usando operações simples (gradientes, ruídos, shapes).

Saídas geradas (JPEG):
 - autumn_forest.jpg
 - green_forest.jpg
 - river_mountain.jpg
 - sunset_lake.jpg
 - flowers_field.jpg
"""
from pathlib import Path
import numpy as np
import cv2

OUT_DIR = Path(__file__).parent
SIZE = (360, 640)  # (altura, largura)

RNG = np.random.default_rng(42)


def sky_gradient(h, w, top, bottom):
    grad = np.zeros((h, w, 3), dtype=np.float32)
    for y in range(h):
        t = y / max(1, h - 1)
        grad[y] = (1 - t) * np.array(top) + t * np.array(bottom)
    return grad


def add_sun(img, center, radius, color):
    cv2.circle(img, center, radius, color, -1, lineType=cv2.LINE_AA)
    return img


def add_clouds(img, amount=6):
    h, w = img.shape[:2]
    for _ in range(amount):
        x = RNG.integers(0, w)
        y = RNG.integers(0, int(h * 0.4))
        rad = RNG.integers(25, 55)
        for dx in (-rad, 0, rad):
            cv2.circle(img, (int(x + dx * 0.5), y), int(rad * RNG.uniform(0.6, 1)), (255, 255, 255), -1, cv2.LINE_AA)
    return img


def add_trees(img, base_y, count, palette):
    h, w = img.shape[:2]
    for _ in range(count):
        x = RNG.integers(0, w)
        trunk_h = RNG.integers(30, 70)
        trunk_w = RNG.integers(4, 7)
        color_trunk = (40, 30, 20)
        cv2.rectangle(img, (x, base_y - trunk_h), (x + trunk_w, base_y), color_trunk, -1)
        foliage_r = RNG.integers(18, 40)
        foliage_color = palette[RNG.integers(0, len(palette))]
        cv2.circle(img, (x + trunk_w // 2, base_y - trunk_h), foliage_r, foliage_color, -1, cv2.LINE_AA)
    return img


def add_flowers(img, area_y, count):
    h, w = img.shape[:2]
    palette = [(220, 80, 200), (80, 220, 120), (255, 180, 60), (255, 255, 255), (120, 150, 255)]
    for _ in range(count):
        x = RNG.integers(0, w)
        y = RNG.integers(area_y, h - 5)
        cv2.circle(img, (x, y), 3, palette[RNG.integers(0, len(palette))], -1, cv2.LINE_AA)
    return img


def add_water(img, top_y, color_top, color_bottom):
    h, w = img.shape[:2]
    water = sky_gradient(h - top_y, w, color_top, color_bottom)
    img[top_y:] = 0.6 * img[top_y:] + 0.4 * water
    # pequenas ondas
    for x in range(0, w, 8):
        y = top_y + int(5 * np.sin(x / 15.0) + RNG.uniform(-2, 2))
        cv2.line(img, (x, y), (x + 4, y), (255, 255, 255), 1)
    return img


def postprocess(img):
    # clamp e conversão para uint8
    img = np.clip(img, 0, 255).astype(np.uint8)
    # leve sharpen
    kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])
    return cv2.filter2D(img, -1, kernel)


def scene_autumn():
    h, w = SIZE
    img = sky_gradient(h, w, (255, 200, 120), (120, 170, 255))
    add_clouds(img, 4)
    ground_y = int(h * 0.65)
    # ground
    img[ground_y:] = (60, 90, 40)
    palette = [(210, 130, 40), (180, 60, 20), (240, 180, 60), (160, 100, 30)]
    add_trees(img, ground_y, 55, palette)
    add_sun(img, (w - 70, 80), 40, (255, 240, 200))
    return postprocess(img)


def scene_green():
    h, w = SIZE
    img = sky_gradient(h, w, (180, 220, 255), (100, 160, 255))
    add_clouds(img, 7)
    ground_y = int(h * 0.6)
    img[ground_y:] = (70, 140, 60)
    palette = [(50, 150, 40), (30, 120, 30), (90, 170, 70)]
    add_trees(img, ground_y, 65, palette)
    return postprocess(img)


def scene_river_mountain():
    h, w = SIZE
    img = sky_gradient(h, w, (200, 220, 255), (140, 180, 255))
    add_clouds(img, 5)
    # montanhas
    for layer, color in enumerate([(120, 120, 140), (90, 100, 120), (70, 80, 100)]):
        peak_y = int(h * (0.55 - layer * 0.07))
        pts = []
        for x in range(0, w + 20, 40):
            y = peak_y + int(40 * np.sin(x / 70.0 + layer) + RNG.uniform(-15, 15)) + layer * 15
            pts.append((x, y))
        pts = np.array([(0, h), *pts, (w, h)])
        cv2.fillPoly(img, [pts], color)
    river_top = int(h * 0.55)
    add_water(img, river_top, (160, 200, 255), (60, 120, 200))
    return postprocess(img)


def scene_sunset_lake():
    h, w = SIZE
    img = sky_gradient(h, w, (255, 180, 90), (60, 40, 120))
    add_clouds(img, 3)
    add_sun(img, (w // 2, int(h * 0.4)), 55, (255, 230, 160))
    lake_top = int(h * 0.5)
    add_water(img, lake_top, (255, 140, 100), (120, 50, 150))
    # silhueta árvores
    silhouette_y = lake_top
    for _ in range(45):
        x = RNG.integers(0, w)
        height = RNG.integers(30, 90)
        cv2.line(img, (x, silhouette_y), (x, silhouette_y - height), (20, 20, 30), 2)
        cv2.circle(img, (x, silhouette_y - height), RNG.integers(10, 25), (30, 30, 40), -1)
    return postprocess(img)


def scene_flowers_field():
    h, w = SIZE
    img = sky_gradient(h, w, (160, 210, 255), (130, 180, 255))
    add_clouds(img, 6)
    ground_y = int(h * 0.55)
    img[ground_y:] = (90, 170, 80)
    add_flowers(img, ground_y, 600)
    palette = [(50, 150, 40), (30, 120, 30), (90, 170, 70)]
    add_trees(img, ground_y, 25, palette)
    return postprocess(img)


SCENES = {
    "autumn_forest.jpg": scene_autumn,
    "green_forest.jpg": scene_green,
    "river_mountain.jpg": scene_river_mountain,
    "sunset_lake.jpg": scene_sunset_lake,
    "flowers_field.jpg": scene_flowers_field,
}


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for name, fn in SCENES.items():
        img = fn()
        cv2.imwrite(str(OUT_DIR / name), cv2.cvtColor(img, cv2.COLOR_RGB2BGR), [int(cv2.IMWRITE_JPEG_QUALITY), 92])
        print("Gerada imagem:", name)
    print("Concluído. Imagens sintéticas mais coloridas foram criadas em:", OUT_DIR)


if __name__ == "__main__":
    main()
