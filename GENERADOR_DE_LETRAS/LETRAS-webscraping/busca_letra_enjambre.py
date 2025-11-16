import requests
from bs4 import BeautifulSoup
from time import sleep
from datetime import datetime
from pathlib import Path

print("🎵 Descargando letras de Enjambre...\n")

# Crear carpeta de salida estilo tuyo
current_dir = Path(__file__).parent.absolute()
output_path = current_dir / 'data' / 'raw' / 'enjambre'
output_path.mkdir(parents=True, exist_ok=True)

# URL base
url = "https://www.letras.com/enjambre/"
base_url = "https://www.letras.com"

# Obtener página principal del artista
page = requests.get(url)
soup = BeautifulSoup(page.text, 'html.parser')

# Extraer solo los enlaces de canciones (evita los que terminan en .html)
links = [
    base_url + a['href'] for a in soup.find_all('a', href=True)
    if a['href'].startswith('/enjambre/') and not a['href'].endswith('.html')
]

# Descargar cada letra
for i, link in enumerate(links, start=1):
    try:
        song_page = requests.get(link)
        song_soup = BeautifulSoup(song_page.text, 'html.parser')

        # Buscar el bloque de letra actualizado
        letra_div = song_soup.find('div', class_='lyric-original')
        if not letra_div:
            print(f"{i}. ⚠️ No se encontró letra en: {link}")
            continue

        # Extraer texto y título
        letra = letra_div.get_text(separator='\n').strip()
        titulo = link.rstrip('/').split('/')[-1]
        file_path = output_path / f"{titulo}.txt"

        # Guardar la letra
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(letra)

        print(f"{i}. ✅ Guardado: {titulo}")
        sleep(2)  # Espera 2 segundos entre descargas

    except Exception as e:
        print(f"{i}. ❌ Error con {link}: {e}")

print("\n🎶 Descarga completada.")
