# minigame.py
import pygame
import random
from constants import *

class FallingObject:
    def __init__(self):
        self.width = 40
        self.height = 40
        self.x = random.randint(0, SCREEN_WIDTH - self.width)
        self.y = -self.height
        self.speed = 5
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

    def update(self):
        self.y += self.speed
        self.rect.y = self.y

    def draw(self, screen):
        pygame.draw.rect(screen, COLOR_WHITE, self.rect)

class Minigame:
    def __init__(self, roxy):
        self.roxy = roxy
        self.active = False
        self.score = 0
        self.objects = []
        self.spawn_timer = 0
        self.game_duration = 30000 # 30 seconds
        self.game_timer = 0
        self.player_width = 100
        self.player_height = 20
        self.player_x = SCREEN_WIDTH // 2 - self.player_width // 2
        self.player_y = SCREEN_HEIGHT - 50
        self.player_rect = pygame.Rect(self.player_x, self.player_y, self.player_width, self.player_height)
        self.font = pygame.font.Font(FONT_PATH, 36)

    def start(self):
        self.active = True
        self.score = 0
        self.objects = []
        self.game_timer = self.game_duration
        self.spawn_timer = 0

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.player_x > 0:
            self.player_x -= 10
        if keys[pygame.K_RIGHT] and self.player_x < SCREEN_WIDTH - self.player_width:
            self.player_x += 10
        self.player_rect.x = self.player_x

    def update(self, dt):
        if not self.active:
            return

        self.game_timer -= dt * 1000
        if self.game_timer <= 0:
            self.end_game()
            return

        self.spawn_timer -= dt * 1000
        if self.spawn_timer <= 0:
            self.objects.append(FallingObject())
            self.spawn_timer = random.randint(500, 1500)

        for obj in self.objects[:]:
            obj.update()
            if self.player_rect.colliderect(obj.rect):
                self.score += 10
                self.objects.remove(obj)
            elif obj.y > SCREEN_HEIGHT:
                self.objects.remove(obj)

    def draw(self, screen):
        if not self.active:
            return

        screen.fill(COLOR_BG)
        pygame.draw.rect(screen, COLOR_BUTTON, self.player_rect)

        for obj in self.objects:
            obj.draw(screen)

        score_surf = self.font.render(f"Puntuación: {self.score}", True, COLOR_WHITE)
        screen.blit(score_surf, (20, 20))

        timer_surf = self.font.render(f"Tiempo: {int(self.game_timer / 1000)}", True, COLOR_WHITE)
        screen.blit(timer_surf, (SCREEN_WIDTH - 200, 20))

    def end_game(self):
        self.active = False
        self.roxy.coins += self.score
        self.roxy.happiness = min(MAX_STAT_VALUE, self.roxy.happiness + self.score // 2)
        print(f"Minijuego terminado. Puntuación: {self.score}")