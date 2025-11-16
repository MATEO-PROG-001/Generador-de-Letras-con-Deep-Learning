**Generador de Letras con Markov (Python)**

Con este proyecto es posible entrenar modelos de cadenas de Markov usando letras de canciones y luego generar nuevas letras al estilo del artista elegido.
He considerado 4 bandas: Panda, Enjambre, Allison y Airbag.
(Las letras NO están incluidas por derechos de autor.)

**Características**

✔ Entrenamiento automático de modelos por artista
✔ Generación de letras estilo cada banda
✔ Scraper para descargar letras (opcional)
✔ Limpieza y análisis básico del corpus
✔ Estructura modular y fácil de extender
✔ Compatible con Python 3.10+

**Instalación**
1. Clona el repositorio
git clone https://github.com/tu-usuario/DEEP_GENERA_LETRA.git
cd DEEP_GENERA_LETRA

2. Instala dependencias
pip install -r requirements.txt

**Cómo agregar letras**

Por temas legales no se incluyen letras reales en este repositorio.
Tú debes crear tus carpetas así:

data/raw/panda/
data/raw/allison/
data/raw/enjambre/
data/raw/airbag/


Y colocar dentro archivos .txt como:

01_cancion.txt
02_cancion.txt
03_cancion.txt


No importa el nombre, solo que tenga extensión .txt.

**Entrenar los modelos**

Ejecuta:

python scripts/entrenar_modelos.py


Este script:

Lee todas las letras de cada banda

Limpia el texto

Genera un modelo Markov

Guarda el archivo en:

models/<banda>_markov_model.json


Ejemplo de salida:

Procesando panda...
Modelo guardado: models/panda_markov_model.json

**Generar nuevas letras**

Ejecuta:

python scripts/generar_letra.py


El script te pedirá elegir una banda:

Elige una banda: panda


Luego generará una letra original al estilo elegido.
Se guardará automáticamente en:

output/<banda>_<fecha>.txt

**Scraper de letras (opcional)**

Este proyecto incluye scripts como:

LETRAS-webscraping/busca_letra_airbag.py


Puedes usarlos para descargar letras automáticamente de tus artistas favoritos.

Puedes editar el nombre de la banda dentro del código para adaptarlo a cualquier artista.

Las letras descargadas se guardarán en:

data/raw/<banda>/

**Advertencia legal**

Este proyecto debe usarse solo con fines educativos y personales.
El autor NO incluye letras protegidas en este repositorio.**
