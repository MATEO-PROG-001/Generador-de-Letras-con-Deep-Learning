import os
import re
from collections import Counter
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

print("🎵 Iniciando análisis completo...\n")

# ======= CONFIGURACIÓN DE RUTAS =======
current_dir = Path(__file__).parent.absolute()

base_path = current_dir / 'data' / 'raw'
output_path = current_dir / 'data' / 'processed'
charts_path = current_dir / 'data' / 'charts'

output_path.mkdir(parents=True, exist_ok=True)
charts_path.mkdir(parents=True, exist_ok=True)

bands = ['enjambre', 'panda', 'allison', 'airbag']

# ======= FUNCIONES =======
def limpiar_texto(texto):
    texto = texto.lower()
    texto = re.sub(r'[^a-záéíóúñü\s]', '', texto)
    return texto

# ======= ANÁLISIS POR BANDA =======
resumen = []
todas_palabras = []

for band in bands:
    band_path = base_path / band
    letras = []
    total_palabras = 0
    
    for file in band_path.glob("*.txt"):
        with open(file, 'r', encoding='utf-8') as f:
            texto = limpiar_texto(f.read())
            palabras = texto.split()
            letras.append(palabras)
            todas_palabras.extend(palabras)
            total_palabras += len(palabras)
    
    palabras_unicas = len(set(p for letra in letras for p in letra))
    riqueza = palabras_unicas / total_palabras if total_palabras > 0 else 0
    contador = Counter(p for letra in letras for p in letra)
    top_palabras = contador.most_common(15)
    
    resumen.append({
        'Banda': band.capitalize(),
        'Canciones': len(letras),
        'Promedio_palabras': round(total_palabras / len(letras), 1) if letras else 0,
        'Palabras_unicas': palabras_unicas,
        'Riqueza_lexica': round(riqueza, 3),
        'Top_palabras': ', '.join([p for p, _ in top_palabras])
    })

# ======= TOP 30 GLOBAL =======
contador_global = Counter(todas_palabras)
top30_global = pd.DataFrame(contador_global.most_common(30), columns=['Palabra', 'Frecuencia'])

# ======= EXPORTAR RESULTADOS =======
df_resumen = pd.DataFrame(resumen)
excel_path = output_path / 'analisis_completo.xlsx'
with pd.ExcelWriter(excel_path) as writer:
    df_resumen.to_excel(writer, sheet_name='Resumen_bandas', index=False)
    top30_global.to_excel(writer, sheet_name='Top30_global', index=False)

print(f"✅ Análisis guardado en: {excel_path}\n")

# ======= GRAFICOS =======
plt.bar(df_resumen['Banda'], df_resumen['Riqueza_lexica'])
plt.title("Riqueza léxica por banda")
plt.ylabel("Índice de riqueza léxica")
plt.savefig(charts_path / 'riqueza_lexica.png')
plt.close()

plt.bar(df_resumen['Banda'], df_resumen['Promedio_palabras'])
plt.title("Promedio de palabras por canción")
plt.ylabel("Palabras promedio")
plt.savefig(charts_path / 'promedio_palabras.png')
plt.close()

print(f"📊 Gráficos guardados en: {charts_path}")
print("🎶 Análisis completo finalizado con éxito.")
