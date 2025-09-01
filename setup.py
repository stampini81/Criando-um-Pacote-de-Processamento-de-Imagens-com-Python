from pathlib import Path
from setuptools import setup, find_packages

BASE_DIR = Path(__file__).parent

# Lê README
long_description = (BASE_DIR / "README.md").read_text(encoding="utf-8")
# Lê requirements.txt
requirements = (BASE_DIR / "requirements.txt").read_text(encoding="utf-8").splitlines()

setup(
    name="dio-image-processing",
    version="0.1.0",
    author="Seu Nome",
    author_email="seu.email@example.com",
    description="Pacote simples de processamento de imagens para estudo (DIO).",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/seuusuario/dio-image-processing",
    packages=find_packages(include=["image_processing", "image_processing.*"]),
    install_requires=requirements,
    python_requires=">=3.9",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Topic :: Scientific/Engineering :: Image Processing",
        "Intended Audience :: Education",
    ],
    keywords="image processing dio example",
)
