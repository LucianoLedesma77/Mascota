# dialogue_manager.py

DIALOGUES = {
    "how_are_you": {
        "question": "¿Cómo te sientes hoy?",
        "answers": [
            {"text": "¡Feliz y con energía!", "morale_boost": 10},
            {"text": "Un poco aburrido.", "morale_boost": 5},
            {"text": "Algo cansado.", "morale_boost": 2},
            {"text": "No muy bien.", "morale_boost": -5},
        ]
    },
    "what_to_do": {
        "question": "¿Qué te gustaría hacer?",
        "answers": [
            {"text": "Jugar a algo nuevo.", "morale_boost": 15},
            {"text": "Aprender algo interesante.", "morale_boost": 10},
            {"text": "Simplemente charlar.", "morale_boost": 8},
            {"text": "Descansar un rato.", "morale_boost": 3},
        ]
    }
}

def get_dialogue(key):
    """
    Devuelve un diálogo específico del diccionario de diálogos.
    """
    return DIALOGUES.get(key)