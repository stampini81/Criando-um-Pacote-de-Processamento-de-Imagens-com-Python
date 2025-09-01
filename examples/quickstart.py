"""Exemplo rápido de uso do pacote image_processing."""
from image_processing.utils import load_image, show_image
from image_processing.processing import resize, rotate, flip, to_gray


def main():
    img = load_image("sample-images/autumn_forest.jpg")
    show_image(img, "Original")
    show_image(resize(img, (320, 240)), "Resize 320x240")
    show_image(rotate(img, 30), "Rotate 30°")
    show_image(flip(img, "vertical"), "Flip vertical")
    gray = to_gray(img)
    # Exibe grayscale como heatmap
    import matplotlib.pyplot as plt

    plt.imshow(gray, cmap="gray")
    plt.title("Gray")
    plt.axis("off")
    plt.show(block=False)


if __name__ == "__main__":
    main()
