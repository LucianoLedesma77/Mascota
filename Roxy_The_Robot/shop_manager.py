# shop_manager.py
import pygame
from constants import *

COSMETICS = {
    "hat": {
        "name": "Sombrero",
        "price": 25,
        "image": "Roxy_The_Robot/assets/cosmetics/hat.png"
    },
    "sunglasses": {
        "name": "Gafas de Sol",
        "price": 30,
        "image": "Roxy_The_Robot/assets/cosmetics/sunglasses.png"
    },
    "scarf": {
        "name": "Bufanda",
        "price": 20,
        "image": "Roxy_The_Robot/assets/cosmetics/scarf.png"
    }
}

class Shop:
    def __init__(self, roxy, font):
        self.roxy = roxy
        self.items = COSMETICS
        self.font = font
        self.item_rects = {}
        self.active = False

    def draw(self, screen):
        if not self.active:
            return

        # Draw a semi-transparent background
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))

        title_surf = self.font.render("Tienda de Cosméticos", True, COLOR_WHITE)
        screen.blit(title_surf, (SCREEN_WIDTH // 2 - title_surf.get_width() // 2, 50))

        y_offset = 150
        for item_id, item_data in self.items.items():
            # Item Name
            name_surf = self.font.render(f"{item_data['name']} - {item_data['price']} monedas", True, COLOR_WHITE)
            screen.blit(name_surf, (100, y_offset))

            # Buy Button
            buy_button_rect = pygame.Rect(SCREEN_WIDTH - 200, y_offset, 150, 40)
            pygame.draw.rect(screen, COLOR_BUTTON, buy_button_rect, border_radius=10)
            buy_text_surf = self.font.render("Comprar", True, COLOR_WHITE)
            screen.blit(buy_text_surf, (buy_button_rect.x + 25, y_offset + 5))
            self.item_rects[item_id] = buy_button_rect
            
            y_offset += 80

    def handle_click(self, pos):
        if not self.active:
            return

        for item_id, rect in self.item_rects.items():
            if rect.collidepoint(pos):
                self.buy_item(item_id)

    def buy_item(self, item_id):
        item_data = self.items[item_id]
        if self.roxy.coins >= item_data["price"]:
            if item_id not in self.roxy.inventory:
                self.roxy.coins -= item_data["price"]
                self.roxy.inventory.append(item_id)
                print(f"Comprado: {item_data['name']}")
                # Equip item for now, will add inventory screen later
                self.roxy.equipped_cosmetics[item_id] = item_data["image"]
            else:
                print("Ya tienes este objeto.")
        else:
            print("No tienes suficientes monedas.")

    def toggle(self):
        self.active = not self.active