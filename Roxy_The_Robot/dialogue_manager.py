# dialogue_manager.py

DIALOGUES = {
    "how_are_you": {
        "question": "¿Cómo te sientes hoy?",
        "answers": [
            {"text": "¡Feliz y con energía!", "morale_boost": 10, "response": "¡Me alegra mucho escuchar eso!"},
            {"text": "Un poco aburrido.", "morale_boost": 5, "response": "Entiendo. ¿Qué te parece si hacemos algo divertido?"},
            {"text": "Algo cansado.", "morale_boost": 2, "response": "A veces un descanso es todo lo que necesitamos."},
            {"text": "No muy bien.", "morale_boost": -5, "response": "Lamento escucharlo. Recuerda que estoy aquí para ti."},
        ]
    },
    "what_to_do": {
        "question": "¿Qué te gustaría hacer?",
        "answers": [
            {"text": "Jugar a algo nuevo.", "morale_boost": 15, "response": "¡Genial! ¡Vamos a divertirnos!"},
            {"text": "Aprender algo interesante.", "morale_boost": 10, "response": "¡Una gran idea! El conocimiento es poder."},
            {"text": "Simplemente charlar.", "morale_boost": 8, "response": "Me encanta charlar contigo."},
            {"text": "Descansar un rato.", "morale_boost": 3, "response": "Descansar es importante para recargar energías."},
        ]
    },
    "low_morale_check": {
        "question": "He notado que tu moral está un poco baja. ¿Está todo bien?",
        "answers": [
            {"text": "Sí, solo estoy un poco cansado.", "morale_boost": 5, "response": "Entiendo. Tómate tu tiempo para descansar."},
            {"text": "No mucho, he tenido un día difícil.", "morale_boost": 10, "response": "Lamento oír eso. Recuerda que los días difíciles no duran para siempre."},
            {"text": "No quiero hablar de eso.", "morale_boost": 2, "response": "Está bien. Estaré aquí si cambias de opinión."},
        ]
    },
    "affirmation": {
        "question": "Recuerda, eres una persona increíble. ¿Qué te gustaría recordar hoy?",
        "answers": [
            {"text": "Que soy fuerte.", "morale_boost": 15, "response": "¡Lo eres! Eres capaz de superar cualquier desafío."},
            {"text": "Que soy valioso.", "morale_boost": 15, "response": "¡Absolutamente! Tu valor es inmenso."},
            {"text": "Que merezco ser feliz.", "morale_boost": 15, "response": "¡Por supuesto que sí! La felicidad es tu derecho."},
        ]
    }
}

def get_dialogue(key):
    """
    Devuelve un diálogo específico del diccionario de diálogos.
    """
    return DIALOGUES.get(key)