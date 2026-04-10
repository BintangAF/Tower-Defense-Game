import math
import pygame
from settings import *

class Arrow(pygame.sprite.Sprite):
    def __init__(self, x, y, angle, *groups):
        super().__init__(*groups)
        self.original_image = pygame.image.load(ARROW_IMG).convert_alpha()
        # self.original_image = pygame.transform.scale(self.original_image, (ARROW_WIDTH, ARROW_HEIGHT))
        self.image = pygame.transform.rotozoom(self.original_image, -angle, 0.2)
        self.rect = self.image.get_rect(center=(x, y))
        self.pos = pygame.math.Vector2(self.rect.center)

        rad = math.radians(angle)
        self.velocity = pygame.math.Vector2(math.cos(rad), math.sin(rad)) * ARROW_SPEED

    def update(self):
        self.pos += self.velocity
        self.rect.center = (round(self.pos.x), round(self.pos.y))
        self.destroy()
        
    def destroy(self):
        if self.rect.right < 0 or self.rect.left > SCREEN_WIDTH or self.rect.bottom < 0 or self.rect.top > SCREEN_HEIGHT:
                self.kill()