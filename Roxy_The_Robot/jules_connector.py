# jules_connector.py

def get_jules_response(user_input: str) -> str:
    """
    Esta función recibe el texto del usuario y devuelve la respuesta de Roxy.
    Aquí es donde la IA avanzada se conectará en el futuro.
    """
    user_input = user_input.lower()
    print(f"Jules recibió: '{user_input}'")

    if "hola" in user_input:
        return "¡Bip bop! ¡Hola! ¿Cómo te sientes hoy?"
    elif "bien" in user_input or "feliz" in user_input:
        return "Mis sensores indican que emites frecuencias positivas. ¡Excelente!"
    elif "mal" in user_input or "triste" in user_input:
        return "Dato recibido. A veces los circuitos se sobrecargan. ¿Quieres hablar de ello?"
    elif not user_input:
        return "..." # No responde si no hay texto
    else:
        return "Procesando... ¡Qué interesante! Cuéntame más."