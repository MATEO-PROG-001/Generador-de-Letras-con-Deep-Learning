import os
import re
import random
from pathlib import Path
import markovify

print("🎤 Entrenando modelo de letras...\n")

# ======= CONFIGURACIÓN =======
current_dir = Path(__file__).resolve().parents[1]

base_path = current_dir / 'data' / 'raw'
model_path = current_dir / 'models'
model_path.mkdir(parents=True, exist_ok=True)

bands = ['enjambre', 'panda', 'allison', 'airbag']

# ======= FUNCIÓN PARA LIMPIAR =======
def limpiar_texto(texto):
    texto = texto.lower()
    texto = re.sub(r'[^a-záéíóúñü\s]', '', texto)
    return texto

# ======= ENTRENAR MODELO POR BANDA =======
for band in bands:
    print(f"🎶 Procesando {band}...")
    band_path = base_path / band
    corpus = ""

    for file in band_path.glob("*.txt"):
        with open(file, "r", encoding="utf-8") as f:
            texto = limpiar_texto(f.read())
            corpus += texto + "\n"

    # Entrenar modelo de Markov
    if corpus.strip():
        model = markovify.NewlineText(corpus, state_size=2)
        model_file = model_path / f"{band}_markov_model.json"
        with open(model_file, "w", encoding="utf-8") as f:
            f.write(model.to_json())
        print(f"✅ Modelo guardado: {model_file}\n")
    else:
        print(f"⚠️ No hay texto suficiente para {band}\n")

print("🎵 Entrenamiento completado.")
