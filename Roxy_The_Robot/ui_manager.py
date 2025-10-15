# ui_manager.py
import pygame

# --- Colores ---
COLOR_WHITE = (255, 255, 255)
COLOR_BLACK = (0, 0, 0)
COLOR_BG = (25, 35, 45)
COLOR_BAR_BG = (50, 60, 70)
COLOR_MORALE = (52, 152, 219)
COLOR_CHARGE = (241, 196, 15)
COLOR_MAINTENANCE = (231, 76, 60)
COLOR_BUTTON = (41, 128, 185)
COLOR_BUTTON_HOVER = (52, 152, 219)

class Button:
    """Clase para crear botones interactivos."""
    def __init__(self, x, y, width, height, text, font):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font
        self.is_hovered = False

    def draw(self, screen):
        """Dibuja el botón."""
        color = COLOR_BUTTON_HOVER if self.is_hovered else COLOR_BUTTON
        pygame.draw.rect(screen, color, self.rect, border_radius=10)
        
        text_surf = self.font.render(self.text, True, COLOR_WHITE)
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)

    def check_hover(self, mouse_pos):
        """Verifica si el mouse está sobre el botón."""
        self.is_hovered = self.rect.collidepoint(mouse_pos)

    def is_clicked(self, event):
        """Verifica si el botón fue presionado."""
        return event.type == pygame.MOUSEBUTTONDOWN and self.is_hovered

# --- Funciones de Dibujo de la UI ---
def draw_stat_bar(screen, x, y, width, height, label, value, max_value, color, font):
    """Dibuja una barra de estado."""
    # Fondo de la barra
    pygame.draw.rect(screen, COLOR_BAR_BG, (x, y, width, height), border_radius=5)
    
    # Valor actual
    fill_width = (value / max_value) * width
    pygame.draw.rect(screen, color, (x, y, fill_width, height), border_radius=5)

    # Etiqueta de texto
    text_surf = font.render(f"{label}: {int(value)}%", True, COLOR_WHITE)
    screen.blit(text_surf, (x, y - 25))

def draw_hud(screen, roxy, font_small, font_medium):
    """Dibuja toda la información de la UI (HUD)."""
    # Nivel y monedas
    level_text = font_medium.render(f"Nivel: {roxy.level}", True, COLOR_WHITE)
    screen.blit(level_text, (20, 20))

    coins_text = font_medium.render(f"Monedas: {roxy.coins}", True, COLOR_WHITE)
    coins_rect = coins_text.get_rect(right=780, top=20)
    screen.blit(coins_text, coins_rect)

    # Barras de estado
    draw_stat_bar(screen, 20, 100, 200, 20, "Moral", roxy.morale, 100, COLOR_MORALE, font_small)
    draw_stat_bar(screen, 290, 100, 200, 20, "Carga", roxy.charge, 100, COLOR_CHARGE, font_small)
    draw_stat_bar(screen, 580, 100, 200, 20, "Mantenimiento", roxy.maintenance, 100, COLOR_MAINTENANCE, font_small)