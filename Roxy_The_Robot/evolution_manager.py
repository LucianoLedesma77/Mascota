# evolution_manager.py
from datetime import date

def check_daily_evolution(roxy):
    """
    Comprueba si es un nuevo día y actualiza el estado de Roxy si es necesario.
    """
    today = date.today()
    if roxy.last_interaction_date < today:
        days_passed = (today - roxy.last_interaction_date).days

        # Lógica de evolución basada en la moral del día anterior
        if roxy.morale > 80:
            # Si estaba feliz, empieza el día con un extra
            roxy.morale = min(100, roxy.morale + 10 * days_passed)
            roxy.dialogue_response = "¡Qué bien te veo hoy! ¿Hacemos algo increíble?"
            roxy.start_dialogue("what_to_do")
        elif roxy.morale < 40:
            # Si estaba triste, empieza un poco decaída
            roxy.morale = max(20, roxy.morale - 10 * days_passed)
            roxy.dialogue_response = "Mmm... no me siento con muchos ánimos hoy."
            roxy.start_dialogue("how_are_you")
        else:
            roxy.dialogue_response = "¡Hola de nuevo! ¿Lista para empezar el día?"

        roxy.last_interaction_date = today
        roxy.dialogue_timer = 4
        return True
    return False