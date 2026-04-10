import pygame
from settings import *
from random import randint

class Enemy(pygame.sprite.Sprite):
    def __init__(self, *groups):
        super().__init__(*groups)                  
        self.speed = ENEMY_SPEED

    def update(self):
        self.rect.y += self.speed
        # self.destroy()

    # def destroy(self):
    #     if self.health <= 0:
    #         self.kill()