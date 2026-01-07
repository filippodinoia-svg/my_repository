#Oggetto del giocatore

import pygame

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill((0, 128, 255))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        # ^ movimento del giocatore, 
        self.speed = 5
        self.health = 5
        self.shoot_cooldown = 0
        self.shoot_cooldown_green = 0
        # ^ attributi del giocatore
        self.iframe_duration = 15  # 15 frame = 0.25 secondi a 60 FPS
        self.iframe_timer = 0
        self.is_invincible = False
        self.facing = 'right'  # Direzione iniziale: 'up', 'down', 'left', 'right'
        # Tipo di arma: 'yellow' o 'green'
        self.weapon_type = 'yellow'
        self.has_green_weapon = False

    def update_position(self, dx=0, dy=0):
        self.rect.x += dx * self.speed
        self.rect.y += dy * self.speed
        # Aggiorna la direzione facing in base al movimento
        if dy < 0:  # Su
            self.facing = 'up'
        elif dy > 0:  # Giù
            self.facing = 'down'
        elif dx < 0:  # Sinistra
            self.facing = 'left'
        elif dx > 0:  # Destra
            self.facing = 'right'
    
    def move(self):
        keys = pygame.key.get_pressed()
        dx = dy = 0
        if keys[pygame.K_LEFT]:
            dx = -1
        if keys[pygame.K_RIGHT]:
            dx = 1
        if keys[pygame.K_UP]:
            dy = -1
        if keys[pygame.K_DOWN]:
            dy = 1
        self.update_position(dx, dy)

    def shoot(self, Projectile, FastProjectile, monsters_group):
        
        projectiles = []
        center_x = self.rect.centerx
        center_y = self.rect.centery
        
        # Converti facing in direzione tuple per Projectile
        direction_map = {
            'up': (0, -1),
            'down': (0, 1),
            'left': (-1, 0),
            'right': (1, 0)
        }
        direction = direction_map[self.facing]
        
        # Sparo giallo
        if self.weapon_type == 'yellow' and self.shoot_cooldown == 0:
            projectile = Projectile(center_x, center_y, direction, monsters_group, speed=10)
            projectiles.append(projectile)
            self.shoot_cooldown = 20  # Cooldown di 0.33 secondi (20 frame a 60 FPS)
        
        # Sparo verde
        elif self.weapon_type == 'green' and self.shoot_cooldown_green == 0 and self.has_green_weapon:
            projectile = FastProjectile(center_x, center_y, direction, monsters_group, speed=15)
            projectiles.append(projectile)
            self.shoot_cooldown_green = 12  # Cooldown di 0.2 secondi (12 frame a 60 FPS) - equilibrato
        
        return projectiles
    
    def take_damage(self, damage):
        # il danno ciene applicato solo se il giocatore non è nel periodo di Iframe
        if not self.is_invincible:
            self.health -= damage
            self.is_invincible = True
            self.iframe_timer = self.iframe_duration
            return True  # Danno applicato
        return False  # Danno bloccato dagli iframe

    def update(self):
        # Aggiorna il timer degli iframe
        if self.iframe_timer > 0:
            self.iframe_timer -= 1
            if self.iframe_timer == 0:
                self.is_invincible = False
        
        # Aggiorna il cooldown dello sparo giallo
        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= 1
        
        # Aggiorna il cooldown dello sparo verde
        if self.shoot_cooldown_green > 0:
            self.shoot_cooldown_green -= 1
    
    def activate_green_weapon(self):
        
        self.has_green_weapon = True
        self.weapon_type = 'green'
    
    def switch_weapon(self):
        
        if self.has_green_weapon:
            if self.weapon_type == 'yellow':
                self.weapon_type = 'green'
            else:
                self.weapon_type = 'yellow'
    
    def draw(self, screen):
        #durante gli iframe cambia colore (usato come debug visivo)
        if self.is_invincible:
            # Lampeggia ogni 5 frame durante l'invincibilità
            if self.iframe_timer % 10 < 5:
                temp_image = self.image.copy()
                temp_image.fill((255, 255, 255))  # Bianco per indicare invincibilità
                screen.blit(temp_image, self.rect)
        else:
            screen.blit(self.image, self.rect)