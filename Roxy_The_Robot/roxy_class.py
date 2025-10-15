import pygame
from task_manager import TaskManager

class Roxy:
    def __init__(self, font_dialogue):
        from save_manager import load_game
        saved_state = load_game()

        from datetime import date, timedelta

        if saved_state:
            self.level = saved_state.get('level', 1)
            self.coins = saved_state.get('coins', 50)
            self.morale = saved_state.get('morale', 100)
            self.charge = saved_state.get('charge', 100)
            self.maintenance = saved_state.get('maintenance', 100)
            self.inventory = saved_state.get('inventory', [])
            self.equipped_cosmetics = saved_state.get('equipped_cosmetics', {})

            # Cargar la fecha o usar la de ayer si no existe para probar la evolución
            last_date_str = saved_state.get('last_interaction_date')
            if last_date_str:
                self.last_interaction_date = date.fromisoformat(last_date_str)
            else:
                self.last_interaction_date = date.today() - timedelta(days=1)
        else:
            self.level = 1
            self.coins = 50
            self.morale = 100
            self.charge = 100
            self.maintenance = 100
            self.inventory = []
            self.equipped_cosmetics = {}
            self.last_interaction_date = date.today()

        self.state = 'idle'
        self.state_timer = 0
        self.images = {
            'idle': pygame.transform.scale(pygame.image.load('Roxy_The_Robot/assets/images/roxy_idle.png').convert_alpha(), (250, 250)),
            'happy': pygame.transform.scale(pygame.image.load('Roxy_The_Robot/assets/images/roxy_happy.png').convert_alpha(), (250, 250))
        }
        self.image = self.images['idle']
        self.rect = self.image.get_rect(center=(400, 350))

        self.cosmetic_images = {}

        self.last_update_time = pygame.time.get_ticks()
        self.stat_decay_interval = 10000

        # --- NUEVOS ATRIBUTOS PARA EL DIÁLOGO ---
        self.dialogue_response = ""
        self.dialogue_timer = 0
        self.font_dialogue = font_dialogue

        self.current_dialogue = None
        self.dialogue_options = []
        # ------------------------------------

        self.task_manager = TaskManager(self)
        self.task_manager.generate_daily_tasks()

    def update(self, dt):
        if self.state == 'happy':
            self.state_timer -= dt
            if self.state_timer <= 0:
                self.set_state('idle')

        self.image = self.images[self.state]

        current_time = pygame.time.get_ticks()
        if current_time - self.last_update_time > self.stat_decay_interval:
            self.morale = max(0, self.morale - 2)
            self.charge = max(0, self.charge - 3)
            self.maintenance = max(0, self.maintenance - 1)
            self.last_update_time = current_time

        if self.morale < 40 and not self.current_dialogue:
            self.start_dialogue("low_morale_check")

        self.task_manager.check_task_completion("update")

        # --- NUEVO: ACTUALIZAR TEMPORIZADOR DEL DIÁLOGO ---
        if self.dialogue_timer > 0:
            self.dialogue_timer -= dt
        # ---------------------------------------------

    def draw(self, screen):
        screen.blit(self.image, self.rect)
        self.draw_cosmetics(screen)
        # --- NUEVO: DIBUJAR BURBUJA DE DIÁLOGO ---
        if self.dialogue_timer > 0:
            self.draw_dialogue_bubble(screen)
        # ---------------------------------------

    def draw_cosmetics(self, screen):
        for item_id, image_path in self.equipped_cosmetics.items():
            if item_id not in self.cosmetic_images:
                self.cosmetic_images[item_id] = pygame.image.load(image_path).convert_alpha()

            cosmetic_image = self.cosmetic_images[item_id]
            # This is a simple implementation, a more robust solution would have offsets per item
            cosmetic_rect = cosmetic_image.get_rect(center=self.rect.center)
            screen.blit(cosmetic_image, cosmetic_rect)

    def draw_dialogue_bubble(self, screen):
        """Dibuja la respuesta de Roxy en una burbuja."""
        text_surf = self.font_dialogue.render(self.dialogue_response, True, (0, 0, 0))
        bubble_rect = text_surf.get_rect(midbottom=self.rect.midtop)
        bubble_rect.width += 20  # Añadir padding
        bubble_rect.height += 10
        bubble_rect.y -= 10 # Espacio sobre la cabeza

        pygame.draw.rect(screen, (240, 240, 240), bubble_rect, border_radius=15)
        pygame.draw.rect(screen, (180, 180, 180), bubble_rect, 2, border_radius=15)
        screen.blit(text_surf, text_surf.get_rect(center=bubble_rect.center))

    def interact(self):
        if self.rect.collidepoint(pygame.mouse.get_pos()):
            self.set_state('happy')
            self.morale = min(100, self.morale + 5)
            self.task_manager.check_task_completion("interact")
            return True
        return False

    def set_state(self, new_state):
        self.state = new_state
        if self.state == 'happy':
            self.state_timer = 2

    # --- NUEVO MÉTODO DE DIÁLOGO ---
    def start_dialogue(self, dialogue_key):
        from dialogue_manager import get_dialogue
        dialogue = get_dialogue(dialogue_key)
        if dialogue:
            self.current_dialogue = dialogue
            # Aquí no creamos los botones, eso se hará en la UI
            self.dialogue_options = dialogue["answers"]
            self.set_state('happy')

    def answer_dialogue(self, answer_index):
        if self.current_dialogue and 0 <= answer_index < len(self.dialogue_options):
            answer = self.dialogue_options[answer_index]
            self.morale = min(100, self.morale + answer["morale_boost"])
            self.current_dialogue = None
            self.dialogue_options = []
            self.set_state('happy')
            self.dialogue_response = answer.get("response", "¡Entendido!")
            self.dialogue_timer = 2

    def perform_maintenance(self):
        self.maintenance = 100
        self.coins += 10
        self.set_state('happy')
        self.task_manager.check_task_completion("maintenance")

    def recharge(self):
        self.charge = 100
        self.coins += 5
        self.set_state('happy')
        self.task_manager.check_task_completion("recharge", recharged=True)

    def get_state_data(self):
        return {
            "level": self.level,
            "coins": self.coins,
            "morale": self.morale,
            "charge": self.charge,
            "maintenance": self.maintenance,
            "last_interaction_date": self.last_interaction_date.isoformat(),
            "inventory": self.inventory,
            "equipped_cosmetics": self.equipped_cosmetics
        }