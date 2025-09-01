# dio-image-processing ![CI](https://github.com/stampini81/Criando-um-Pacote-de-Processamento-de-Imagens-com-Python/actions/workflows/ci.yml/badge.svg)

> Pacote educacional de processamento de imagens para o bootcamp / curso da DIO.

## ✨ Destaques
- Carregamento e salvamento de imagens (`utils.io`).
- Visualização rápida e grade de imagens (`utils.plot`).
- Transformações básicas: resize, rotate, flip, grayscale (`processing.transformation`).
- Combinação (alpha blending) de duas imagens (`processing.combination`).
- Estrutura simples e preparada para publicação no TestPyPI / PyPI.

## 📦 Instalação (depois de publicado)
```bash
pip install dio-image-processing
```

Para instalar diretamente do diretório (desenvolvimento):
```bash
pip install -e .
```

## ⚙️ Execução do Projeto (Passo a Passo no PowerShell / Windows)

```powershell
# 1. Criar e ativar ambiente virtual
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Instalar dependências de runtime
pip install -r requirements.txt

# 3. Instalar o pacote em modo editável (desenvolvimento)
pip install -e .

# 4. (Opcional) Gerar/recriar imagens sintéticas
python .\sample-images\GENERATE_SAMPLE_IMAGES.py

# 5. Visualizar imagens em grade
python .\examples\show_grid.py

# 6. Executar script de demonstração rápido
python .\examples\quickstart.py

# 7. Rodar testes automatizados
pytest -q

# 8. Construir distribuições (método moderno)
python -m build

# 9. (Alternativa clássica) Construir via setup.py
python setup.py sdist bdist_wheel

# 10. Publicar no TestPyPI
python -m twine upload --repository testpypi dist/*

# 11. Instalar do TestPyPI para validar (sem dependências para evitar conflitos)
pip install --index-url https://test.pypi.org/simple/ --no-deps dio-image-processing

# 12. Publicar no PyPI oficial (após validar)
python -m twine upload dist/*
```

Atalho mínimo (já dentro de um venv existente) para só gerar imagens e abrir a grade:
```powershell
python .\sample-images\GENERATE_SAMPLE_IMAGES.py; python .\examples\show_grid.py
```

## 🚀 Uso Rápido
```python
from image_processing.utils import load_image, show_image
from image_processing.processing import resize, rotate, flip, to_gray, blend

img = load_image("sample-images/autumn_forest.jpg")
show_image(img, "Original")

small = resize(img, (320, 240))
rot = rotate(img, 45)
flipped = flip(img, "vertical")
gray = to_gray(img)
```

Blending de duas imagens do mesmo tamanho:
```python
img1 = load_image("sample-images/autumn_forest.jpg")
img2 = load_image("sample-images/green_forest.jpg")
blend_img = blend(resize(img1, (400,300)), resize(img2, (400,300)), alpha=0.6)
show_image(blend_img, "Blend")
```

## 🖼 Imagens de Exemplo
As imagens em `sample-images/` são geradas proceduralmente (sem copyright) pelo script `sample-images/GENERATE_SAMPLE_IMAGES.py`.

Lista atual:
```
autumn_forest.jpg
green_forest.jpg
river_mountain.jpg
sunset_lake.jpg
flowers_field.jpg
```
Para recriar:
```bash
python sample-images/GENERATE_SAMPLE_IMAGES.py
```
Visualizar rapidamente em grade:
```bash
python examples/show_grid.py
```

## 🗂 Estrutura do Projeto
```
.
├── image_processing/
│   ├── __init__.py
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── io.py
│   │   └── plot.py
│   └── processing/
│       ├── __init__.py
│       ├── transformation.py
│       └── combination.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## 🧪 Testes Rápidos Interativos (Jupyter / Colab)
```python
from image_processing.utils import load_images_from_folder, show_images_grid
imgs = load_images_from_folder("sample-images")
show_images_grid(imgs, cols=3)
```

## 🔨 Como Construir as Distribuições
Instale as dependências de build modernas:
```bash
pip install --upgrade build twine
```
Gere `sdist` e `wheel`:
```bash
python -m build
```
Arquivos gerados ficarão em `dist/`.

### (Alternativa clássica usando setup.py)
```bash
python setup.py sdist bdist_wheel
```
Também gerará os artefatos em `dist/`.

### Comandos básicos (como nos slides)
```bash
python -m pip install --upgrade pip
python -m pip install --user twine
python -m pip install --user setuptools
```

## 🚢 Publicação
TestPyPI primeiro:
```bash
python -m twine upload --repository testpypi dist/*
# instalar do TestPyPI
pip install --index-url https://test.pypi.org/simple/ --no-deps dio-image-processing
```
Depois publique no PyPI oficial:
```bash
python -m twine upload dist/*
```

## 📌 Roadmap Futuro
- Filtros (blur, sharpen, edge detection)
- Augmentations extras (crop, brightness, contrast)
- Integração com Pillow / scikit-image
- Testes unitários (pytest) e CI

## 📝 Licença
MIT. Sinta-se livre para usar e evoluir.

---
Feito para demonstrar habilidades em empacotamento Python e processamento de imagens.✨
