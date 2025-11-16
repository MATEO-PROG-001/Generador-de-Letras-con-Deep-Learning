import os
from pathlib import Path
import pandas as pd

# Ruta base (ajusta si tu script está en otro nivel)
current_dir = Path(__file__).resolve().parent
base_path = current_dir / 'data' / 'raw'

# Grupos
grupos = ['enjambre', 'airbag', 'allison', 'panda']

# Lista para guardar los datos
data = []

for grupo in grupos:
    folder = base_path / grupo
    for file_name in os.listdir(folder):
        if file_name.endswith('.txt'):
            file_path = folder / file_name
            with open(file_path, 'r', encoding='utf-8') as f:
                letra = f.read().strip()
            data.append({
                'grupo': grupo,
                'titulo': file_name.replace('.txt', ''),
                'letra': letra
            })

# Convertir a DataFrame
df = pd.DataFrame(data)

# Guardar en CSV general
output_csv = current_dir / 'data' / 'letras_completas.csv'
df.to_csv(output_csv, index=False, encoding='utf-8-sig')

print(f'✅ Se han cargado {len(df)} canciones en total.')
print(f'📁 Archivo generado en: {output_csv}')
print(df.head())
