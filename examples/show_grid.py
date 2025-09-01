"""Mostra as imagens geradas em sample-images/ em uma grade."""
from image_processing.utils import load_images_from_folder, show_images_grid

def main():
    imgs = load_images_from_folder("sample-images")
    if not imgs:
        print("Nenhuma imagem encontrada. Rode: python sample-images/GENERATE_SAMPLE_IMAGES.py")
        return
    show_images_grid(imgs, cols=3)

if __name__ == "__main__":
    main()
