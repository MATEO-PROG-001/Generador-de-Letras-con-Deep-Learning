import os
import markovify
from pathlib import Path
from datetime import datetime

print("🎤 Generador de letras (Markov 3) con guardado automático…\n")

# ========================
# CONFIGURACIÓN
# ========================
current_dir = Path(__file__).parent.absolute()
model_path = current_dir / 'models'
output_path = current_dir / 'output'
output_path.mkdir(parents=True, exist_ok=True)

bands = {
    "enjambre": " Enjambre",
    "panda": " Panda",
    "allison": " Allison",
    "airbag": " Airbag"
}

# ========================
# CARGAR MODELO
# ========================
def cargar_modelo(banda):
    file_path = model_path / f"{banda}_markov_model.json"
    if not file_path.exists():
        print(f"⚠️ No se encontró el modelo para {banda}")
        return None

    with open(file_path, "r", encoding="utf-8") as f:
        return markovify.NewlineText.from_json(f.read())


# ========================
# GENERAR ORACIÓN
# ========================
def generar_oracion(modelo):
    for _ in range(50):
        linea = modelo.make_sentence(max_overlap_ratio=0.8, tries=200)
        if linea and len(linea.split()) >= 4:
            return linea
    return None


# ========================
# GENERAR ESTROFA
# ========================
def generar_estrofa(modelo, lineas=6):
    estrofa = []
    for _ in range(lineas):
        linea = generar_oracion(modelo)
        if linea:
            estrofa.append(linea)
    return "\n".join(estrofa)


# ========================
# GENERAR CANCIÓN COMPLETA
# ========================
def generar_cancion(modelo):
    cancion = ""

    cancion += "🎵 Verso 1\n"
    cancion += generar_estrofa(modelo, 6) + "\n\n"

    cancion += "🎶 Pre-Coro\n"
    cancion += generar_estrofa(modelo, 3) + "\n\n"

    cancion += "🔥 Coro\n"
    cancion += generar_estrofa(modelo, 6) + "\n\n"

    cancion += "🎵 Verso 2\n"
    cancion += generar_estrofa(modelo, 6) + "\n\n"

    return cancion


# ========================
# GUARDAR CANCIÓN EN TXT
# ========================
def guardar_cancion(banda, letra):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
    filename = f"{banda}_{timestamp}.txt"
    filepath = output_path / filename

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(letra)

    print(f"\n💾 Letra guardada en:\n{filepath}\n")


# ========================
# MENÚ PRINCIPAL
# ========================
print("Selecciona una banda:")
for key, value in bands.items():
    print(f" - {key} = {value}")

banda = input("\n👉 Escribe la banda: ").strip().lower()

modelo = cargar_modelo(banda)

if modelo:
    print(f"\nGenerando letra al estilo de {bands[banda]}...\n")
    letra = generar_cancion(modelo)
    print(letra)

    # Guardar
    guardar_cancion(banda, letra)

else:
    print("\n❌ No se pudo generar la letra.")
