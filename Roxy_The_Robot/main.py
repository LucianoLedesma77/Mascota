# main.py
import pygame
import sys
from roxy_class import Roxy
from ui_manager import draw_hud, Button
from save_manager import save_game

pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Roxy - Tu Compañera Interactiva")
clock = pygame.time.Clock()

try:
    font_small = pygame.font.Font("assets/fonts/VCR_OSD_MONO.ttf", 18)
    font_medium = pygame.font.Font("assets/fonts/VCR_OSD_MONO.ttf", 24)
except FileNotFoundError:
    print("Error: Fuente no encontrada. Usando fuente por defecto.")
    font_small = pygame.font.SysFont(None, 24)
    font_medium = pygame.font.SysFont(None, 32)

COLOR_BG = (25, 35, 45)
COLOR_WHITE = (255, 255, 255)

roxy = Roxy()
buttons = {
    "recharge": Button(50, 530, 200, 50, "Recargar", font_medium),
    "maintenance": Button(550, 530, 200, 50, "Mantenimiento", font_medium),
}

# --- NUEVAS VARIABLES PARA EL DIÁLOGO ---
dialogue_buttons = []
# ------------------------------------

from evolution_manager import check_daily_evolution

def main_loop():
    running = True
    # Comprobar la evolución diaria al iniciar
    if check_daily_evolution(roxy):
        update_dialogue_buttons() # Actualizar botones si la evolución inició un diálogo
    else:
        # Si no es un nuevo día, empezar con un diálogo estándar
        roxy.start_dialogue("how_are_you")
        update_dialogue_buttons()

    while running:
        dt = clock.tick(60) / 1000.0
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                save_game(roxy.get_state_data())
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                # Interacciones con botones principales
                if buttons["recharge"].is_clicked(event):
                    roxy.recharge()
                elif buttons["maintenance"].is_clicked(event):
                    roxy.perform_maintenance()

                # Interacción con opciones de diálogo
                for i, button in enumerate(dialogue_buttons):
                    if button.is_clicked(event):
                        roxy.answer_dialogue(i)
                        # Opcional: Iniciar un nuevo diálogo o simplemente cerrar
                        if roxy.current_dialogue is None:
                            dialogue_buttons.clear()
                        else:
                            update_dialogue_buttons()

                # Interacción con Roxy (si no hay diálogo)
                if not roxy.current_dialogue and roxy.interact():
                     roxy.start_dialogue("what_to_do") # Inicia otro diálogo al interactuar
                     update_dialogue_buttons()

        # Actualizar estado de hover de los botones
        for button in buttons.values():
            button.check_hover(mouse_pos)
        for button in dialogue_buttons:
            button.check_hover(mouse_pos)

        roxy.update(dt)

        screen.fill(COLOR_BG)

        draw_hud(screen, roxy, font_small, font_medium)
        for button in buttons.values():
            button.draw(screen)

        # Dibujar diálogo si está activo
        if roxy.current_dialogue:
            draw_dialogue()

        roxy.draw(screen)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

def update_dialogue_buttons():
    """Crea o actualiza los botones para el diálogo actual."""
    global dialogue_buttons
    dialogue_buttons.clear()
    if roxy.current_dialogue:
        answers = roxy.dialogue_options
        button_height = 40
        button_width = 700
        start_y = SCREEN_HEIGHT - (button_height + 10) * len(answers) - 20
        for i, answer in enumerate(answers):
            y = start_y + i * (button_height + 10)
            btn = Button(50, y, button_width, button_height, answer["text"], font_small)
            dialogue_buttons.append(btn)

def draw_dialogue():
    """Dibuja la pregunta del diálogo y los botones de respuesta."""
    # Dibujar la pregunta
    question_text = roxy.current_dialogue["question"]
    question_surf = font_medium.render(question_text, True, COLOR_WHITE)
    question_rect = question_surf.get_rect(center=(SCREEN_WIDTH / 2, 450))
    screen.blit(question_surf, question_rect)

    # Dibujar los botones de respuesta
    for button in dialogue_buttons:
        button.draw(screen)

if __name__ == "__main__":
    main_loop()