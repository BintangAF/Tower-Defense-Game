import pygame
from settings import *
from enemy import Enemy
from random import randint

class RockGolem(Enemy):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load(E_ROCK_GOLEM_IMG)                                    
        self.image = pygame.transform.rotozoom(self.image, 0, 3)
        self.rect = self.image.get_rect(midbottom=(randint(50, 550), 0))    
        self.health = 3      
