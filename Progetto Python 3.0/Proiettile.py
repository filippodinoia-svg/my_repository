#proiettile che spara il Giocatore

import pygame


class Projectile(pygame.sprite.Sprite):
    def __init__(self, x, y, direction, monsters_group, speed=10):
        super().__init__()
        #proiettile a forma di cerchio giallo
        self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (255, 255, 0), (10, 10), 10)
        self.rect = self.image.get_rect(center=(x, y))
        self.direction = direction
        self.speed = speed
        self.monsters_group = monsters_group  # Riferimento al gruppo mostri
        self.damage = 1

    def update(self):
        self.rect.x += self.direction[0] * self.speed
        self.rect.y += self.direction[1] * self.speed
        
        # Gestione collisioni con i mostri
        hit_monsters = pygame.sprite.spritecollide(self, self.monsters_group, False)
        if hit_monsters:
            for monster in hit_monsters:
                monster.take_damage(self.damage)  # Usa il metodo take_damage
            self.kill()  # Rimuovi il proiettile dopo aver colpito
        
        # Rimuovi il proiettile se esce dallo schermo
        if (self.rect.right < 0 or self.rect.left > pygame.display.get_surface().get_width() or
            self.rect.bottom < 0 or self.rect.top > pygame.display.get_surface().get_height()):
            self.kill()
            


class FastProjectile(pygame.sprite.Sprite):
    def __init__(self, x, y, direction, monsters_group, speed=15):
        super().__init__()
        #proiettile a forma di cerchio verde
        self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (0, 255, 0), (10, 10), 10)
        self.rect = self.image.get_rect(center=(x, y))
        self.direction = direction
        self.speed = speed
        self.monsters_group = monsters_group  # Riferimento al gruppo mostri
        self.damage = 1

    def update(self):
        self.rect.x += self.direction[0] * self.speed
        self.rect.y += self.direction[1] * self.speed
        
        # Gestione collisioni con i mostri
        hit_monsters = pygame.sprite.spritecollide(self, self.monsters_group, False)
        if hit_monsters:
            for monster in hit_monsters:
                monster.take_damage(self.damage)  # Usa il metodo take_damage
            self.kill()  # Rimuovi il proiettile dopo aver colpito
        
        # Rimuovi il proiettile se esce dallo schermo
        if (self.rect.right < 0 or self.rect.left > pygame.display.get_surface().get_width() or
            self.rect.bottom < 0 or self.rect.top > pygame.display.get_surface().get_height()):
            self.kill()
            



class MonsterProjectile(pygame.sprite.Sprite):
    def __init__(self, x, y, direction, player, speed=10):
        super().__init__()
        #proiettile a forma di cerchio rosa
        self.image = pygame.Surface((15, 15), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (255, 192, 203), (10, 10), 10)
        self.rect = self.image.get_rect(center=(x, y))
        self.direction = direction
        self.speed = speed
        self.player = player  # Riferimento al giocatore
        self.damage = 1

    def update(self):
        self.rect.x += self.direction[0] * self.speed
        self.rect.y += self.direction[1] * self.speed
        
        # Gestione collisione con il giocatore
        if self.rect.colliderect(self.player.rect):
            self.player.take_damage(self.damage)  # Usa il metodo take_damage del giocatore
            self.kill()  # Rimuovi il proiettile dopo aver colpito
        
        # Rimuovi il proiettile se esce dallo schermo
        if (self.rect.right < 0 or self.rect.left > pygame.display.get_surface().get_width() or
            self.rect.bottom < 0 or self.rect.top > pygame.display.get_surface().get_height()):
            self.kill()