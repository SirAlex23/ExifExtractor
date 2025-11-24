# 🕵️‍♂️ ExifExtractor: Herramienta Forense de Metadatos

[![Python Badge](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![Forensics Badge](https://img.shields.io/badge/Techs-Forense%2FMetadata%2FPIL-darkgreen?style=for-the-badge)](https://github.com/[tu-usuario]/ExifExtractor)
[![Repo Size](https://img.shields.io/github/repo-size/[tu-usuario]/ExifExtractor?style=for-the-badge)](https://github.com/[tu-usuario]/ExifExtractor)

## 📸 Propósito del Proyecto

**ExifExtractor** es una herramienta de ciberseguridad forense diseñada para **extraer metadatos** ocultos (EXIF Data) de archivos de imagen (JPG/JPEG).

Este proyecto ilustra el riesgo de privacidad que suponen los metadatos, que pueden revelar involuntariamente la **ubicación GPS exacta**, el modelo de la cámara, y la fecha de captura de una fotografía.

## 🚀 Características Clave

* **Extracción Detallada:** Capacidad para leer y mapear todos los *tags* EXIF (Fabricante, Modelo, Software, etc.).
* **Decodificación GPS:** Conversión de las coordenadas GPS crudas (formato Grados, Minutos, Segundos) a un formato **decimal** legible, útil para geolocalización.
* **Alerta de Riesgo:** Muestra una URL de Google Maps para confirmar la ubicación y advierte sobre la exposición de datos sensibles.
* **CLI Profesional:** Utiliza `argparse` para una interfaz de línea de comandos limpia y eficiente.

## 🛠️ Tecnologías Utilizadas

* **Lenguaje:** Python 3.x
* **Librerías Clave:**
    * **`Pillow` (PIL):** Librería estándar para el procesamiento y manejo de imágenes en Python, utilizada para leer los *tags* EXIF.
    * **`argparse`:** Para gestionar la entrada de la ruta del archivo desde la terminal.
    * **Módulos estándar:** `math` y utilidades del sistema.

## ⚙️ Instalación y Ejecución (CLI)

Sigue estos pasos para utilizar la herramienta en tu terminal.

### Requisitos

Necesitas tener **Python 3** y la librería `Pillow` instalada.

```bash
pip install Pillow
