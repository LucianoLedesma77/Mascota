# main.py
import pygame
import sys
from roxy_class import Roxy
from ui_manager import draw_hud, Button, DropdownMenu, draw_task_screen
from save_manager import save_game
from constants import *
from minigame import Minigame
from shop_manager import Shop

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Roxy - Tu Compañera Interactiva")
clock = pygame.time.Clock()

try:
    font_small = pygame.font.Font(FONT_PATH, 18)
    font_medium = pygame.font.Font(FONT_PATH, 24)
    font_large = pygame.font.Font(FONT_PATH, 36)
    font_dialogue = pygame.font.Font(FONT_PATH, 20)
except FileNotFoundError:
    print("Error: Font not found. Using default font.")
    font_small = pygame.font.SysFont(None, 24)
    font_medium = pygame.font.SysFont(None, 32)
    font_large = pygame.font.SysFont(None, 48)
    font_dialogue = pygame.font.SysFont(None, 28)


roxy = Roxy(font_dialogue)
buttons = {
    "recharge": Button(50, 530, 200, 50, "Recargar", font_medium),
    "maintenance": Button(550, 530, 200, 50, "Mantenimiento", font_medium),
}
game_menu = DropdownMenu(300, 20, 200, 50, font_medium, ["Minijuego", "Tienda", "Tareas"])
minigame = Minigame(roxy, font_large)
shop = Shop(roxy, font_medium)
task_screen_active = False

# --- NUEVAS VARIABLES PARA EL DIÁLOGO ---
dialogue_buttons = []
# ------------------------------------

from evolution_manager import check_daily_evolution

def main_loop():
    global task_screen_active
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
                selected_option = game_menu.handle_click(mouse_pos)
                if selected_option == "Minijuego":
                    minigame.start()
                    roxy.task_manager.check_task_completion("play_minigame", minigame_played=True)
                elif selected_option == "Tienda":
                    shop.toggle()
                elif selected_option == "Tareas":
                    task_screen_active = not task_screen_active

                if shop.active:
                    shop.handle_click(mouse_pos)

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

        if minigame.active:
            minigame.handle_input()

        roxy.update(dt)
        minigame.update(dt)

        screen.fill(COLOR_BG)

        if minigame.active:
            minigame.draw(screen)
        else:
            draw_hud(screen, roxy, font_small, font_medium)
            for button in buttons.values():
                button.draw(screen)

            # Dibujar diálogo si está activo
            if roxy.current_dialogue:
                draw_dialogue()

            roxy.draw(screen)
            game_menu.draw(screen)
            if shop.active:
                shop.draw(screen)
            if task_screen_active:
                draw_task_screen(screen, roxy.task_manager, font_medium)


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