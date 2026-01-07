#Classe per gestire le stanze del gioco

import pygame
import random
from Monster import Monster

class Pickup(pygame.sprite.Sprite):
    def __init__(self, pos, kind='fast'):
        super().__init__()
        self.kind = kind  # 'fast' or 'strong' or 'charged'
        size = 20
        self.image = pygame.Surface((size, size), pygame.SRCALPHA)
        if kind == 'fast':
            color = (0, 255, 0)
        elif kind == 'charged':
            color = (0, 0, 255) 
        else:
            color = (255, 165, 0)
        pygame.draw.circle(self.image, color, (size//2, size//2), size//2)
        self.rect = self.image.get_rect(center=pos)


class Room:
    def __init__(self, width, height, num_monsters=5, num_pickups=0):
        self.width = width
        self.height = height
        self.monsters = pygame.sprite.Group()
        self.pickups = pygame.sprite.Group()
        
        # Genera mostri
        for _ in range(num_monsters):
            x = random.randint(50, width - 50)
            y = random.randint(50, height - 50)
            monster = Monster(x, y, health=5, damage=1)
            self.monsters.add(monster)
        
        # Genera pickup
        for _ in range(num_pickups):
            x = random.randint(50, width - 50)
            y = random.randint(50, height - 50)
            kind = random.choice(['fast', 'strong', 'charged'])
            pickup = Pickup((x, y), kind)
            self.pickups.add(pickup)
