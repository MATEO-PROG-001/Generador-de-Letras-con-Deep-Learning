*Generador de Letras con Markov (Python)*

Con este proyecto es posible entrenar modelos de cadenas de Markov usando letras de canciones y luego generar nuevas letras al estilo del artista elegido.
He considerado 4 bandas que me parecen interesantes como Panda, Enjambre, Allison y Airbag.(Las letras no estan incluidas por derechos de autor)

*Características*

✔ Entrenamiento automático de modelos por artista
✔ Generación de letras estilo cada banda
✔ Scraper para descargar letras (opcional)
✔ Limpieza y análisis básico de corpus
✔ Estructura modular y fácil de extender
✔ Compatible con Python 3.10+

*Instalación*

Clona el repositorio:

git clone https://github.com/tu-usuario/DEEP_GENERA_LETRA.git
cd DEEP_GENERA_LETRA


*Instala dependencias:*

pip install -r requirements.txt

*Cómo agregar letras:*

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


No importa el nombre, solo que la extensión sea .txt.

*Entrenar los modelos*

Ejecuta:

python scripts/entrenar_modelos.py

Esto:

Lee todas las letras de cada banda

Limpia el texto

Genera un modelo Markov

Lo guarda en models/<banda>_markov_model.json

Mensaje esperado:

Procesando panda...
Modelo guardado: models/panda_markov_model.json

*Generar nuevas letras*

Ejecuta:

python scripts/generar_letra.py


El script te pedirá elegir una banda, por ejemplo:

Elige una banda: panda

luego generará una letra original usando el modelo entrenado.

Puedes guardar la letra automáticamente en:

output/<banda>_<fecha>.txt

Scraper de letras (opcional)

Si deseas llenar tus carpetas automáticamente, este proyecto incluye:

\LETRAS-webscraping\busca_letra_airbag.py y las demas.

Con este script puedes conseguir la banda que tu prefieras, como ves en este proyecto yo decidi elegir 4 bandas 
que me gustan, sin embargo tu puedes modificar el nombre de la banda dentro del codigo a la banda o artista que tu desees.

Las guarda en data/raw/<banda>/


*Advertencia legal*
Este script solo debe utilizarse con fines educativos y personales.
El autor NO incluye letras protegidas en este repositorio.
