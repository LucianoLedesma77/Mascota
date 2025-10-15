# save_manager.py
import json
import os

SAVE_FILE = "roxy_save.json"

def save_game(state):
    """Guarda el estado actual del juego en un archivo JSON."""
    try:
        with open(SAVE_FILE, 'w') as f:
            json.dump(state, f, indent=4)
    except IOError as e:
        print(f"Error al guardar el juego: {e}")

def load_game():
    """Carga el estado del juego desde un archivo JSON, si existe."""
    if not os.path.exists(SAVE_FILE):
        return None  # No hay partida guardada
    try:
        with open(SAVE_FILE, 'r') as f:
            return json.load(f)
    except (IOError, json.JSONDecodeError) as e:
        print(f"Error al cargar el juego: {e}")
        return None