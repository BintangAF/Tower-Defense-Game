import math
import pygame
from settings import *
from arrow import Arrow

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, *groups):
        super().__init__(*groups)
        self.x = x
        self.y = y
        self.original_image = pygame.image.load(BOW_IMG).convert_alpha()
        self.original_image = pygame.transform.scale(self.original_image, (BOW_WIDTH, BOW_HEIGHT))
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect(center=(x, y))
        self.sound = pygame.mixer.Sound(BOW_SOUND)
        self.sound.set_volume(0.5)
        self.angle = 0
        self.last_shot_time = 0
        self.shoot_cooldown = 1000

    def shoot(self, mouse_pos, current_time, arrow_group):
        if current_time - self.last_shot_time < self.shoot_cooldown:
            return

        dx = mouse_pos[0] - self.rect.centerx
        dy = mouse_pos[1] - self.rect.centery
        angle = math.degrees(math.atan2(dy, dx))

        arrow = Arrow(self.rect.centerx, self.rect.centery, angle)
        arrow_group.add(arrow)
        self.last_shot_time = current_time

        self.sound.play()

    def update_direction(self, angle):
        self.angle = angle
        self.image = pygame.transform.rotate(self.original_image, -angle)
        self.rect = self.image.get_rect(center=(self.x, self.y))

    def update(self, mouse, angle):
        self.update_direction(angle)