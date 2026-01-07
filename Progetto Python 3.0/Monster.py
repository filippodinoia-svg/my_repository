#ogetto mostro

import pygame

class Monster(pygame.sprite.Sprite):
    def __init__(self, x, y, health, damage):
        super().__init__()
        self.health = health
        self.damage = damage
        self.image = pygame.Surface((40, 40))
        self.image.fill((255, 0, 0))  # Rosso
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.timer = 0  # Timer per quando viene danneggiato per il cambio colore

    def move_towards_player(self, player):
        if self.rect.x < player.rect.x:
            self.rect.x += 1
        elif self.rect.x > player.rect.x:
            self.rect.x -= 1

        if self.rect.y < player.rect.y:
            self.rect.y += 1
        elif self.rect.y > player.rect.y:
            self.rect.y -= 1

    def attack(self, player):
        player.health -= self.damage
        player.iframe_timer = player.iframe_duration
        if player.health < 0:
            player.health = 0

    def take_damage(self, damage):
        self.health -= damage
        self.timer = 10  # Attiva il cambio colore per 10 frame
        if self.health <= 0:
            self.kill()  # Rimuovi il mostro se la salute è 0 o meno
    
    def update(self):
        # Aggiorna il timer del cambio colore
        if self.timer > 0:
            self.timer -= 1
    
    def draw (self, screen):
        #quando viene danneggiato cambia colore diventando rosso chiaro con la stessa logica del giocatore
        screen.blit(self.image, self.rect)
        if self.timer > 0:
            overlay = pygame.Surface((self.rect.width, self.rect.height), pygame.SRCALPHA)
            overlay.fill((255, 100, 100))  
            screen.blit(overlay, self.rect.topleft)
    
class HeavyMonster(Monster):
    def __init__(self, x, y):
        super().__init__(x, y, health=5, damage=2)
        self.image = pygame.Surface((60, 60))
        self.image.fill((139, 69, 19))  # Marrone per il mostro pesante
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.health = 7 #più salute perché è un mostro pesante
        self.damage = 2 #più danno perché è un mostro pesante
        # Coordinate float per movimento fluido
        self.float_x = float(x)
        self.float_y = float(y)

    def move_towards_player(self, player):
        if self.float_x < player.rect.x:
            self.float_x += 0.5
        elif self.float_x > player.rect.x:
            self.float_x -= 0.5

        if self.float_y < player.rect.y:
            self.float_y += 0.5
        elif self.float_y > player.rect.y:
            self.float_y -= 0.5
        
        # Aggiorna le coordinate del rect
        self.rect.x = int(self.float_x)
        self.rect.y = int(self.float_y)
    
    def attack(self, player):
        player.health -= self.damage
        player.iframe_timer = player.iframe_duration
        if player.health < 0:
            player.health = 0

    def take_damage(self, damage):
        self.health -= damage
        self.timer = 10  # Attiva il cambio colore per 10 frame
        if self.health <= 0:
            self.kill()  # Rimuovi il mostro se la salute è 0 o meno
    
    def update(self):
        # Aggiorna il timer del cambio colore
        if self.timer > 0:
            self.timer -= 1
    
    def draw (self, screen):
        #quando viene danneggiato cambia colore diventando rosso chiaro con la stessa logica del giocatore
        screen.blit(self.image, self.rect)
        if self.timer > 0:
            overlay = pygame.Surface((self.rect.width, self.rect.height), pygame.SRCALPHA)
            overlay.fill((129, 59, 10))  # Marrone chiaro 
            screen.blit(overlay, self.rect.topleft)

class SpeedyMonster(Monster):
    def __init__(self, x, y):
        super().__init__(x, y, health=5, damage=2)
        self.image = pygame.Surface((30, 30))
        self.image.fill((255, 165, 0))  # Arancione per il mostro veloce
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.health = 3 #meno salute perché è un mostro veloce
        self.damage = 1
        # Coordinate float per movimento fluido
        self.float_x = float(x)
        self.float_y = float(y)

    def move_towards_player(self, player):
        if self.float_x < player.rect.x:
            self.float_x += 2
        elif self.float_x > player.rect.x:
            self.float_x -= 2

        if self.float_y < player.rect.y:
            self.float_y += 2
        elif self.float_y > player.rect.y:
            self.float_y -= 2
        
        # Aggiorna le coordinate del rect
        self.rect.x = int(self.float_x)
        self.rect.y = int(self.float_y)
    
    def attack(self, player):
        player.health -= self.damage
        player.iframe_timer = player.iframe_duration
        if player.health < 0:
            player.health = 0

    def take_damage(self, damage):
        self.health -= damage
        self.timer = 10  # Attiva il cambio colore per 10 frame
        if self.health <= 0:
            self.kill()  # Rimuovi il mostro se la salute è 0 o meno
    
    def update(self):
        # Aggiorna il timer del cambio colore
        if self.timer > 0:
            self.timer -= 1
    
    def draw (self, screen):
        #quando viene danneggiato cambia colore diventando rosso chiaro con la stessa logica del giocatore
        screen.blit(self.image, self.rect)
        if self.timer > 0:
            overlay = pygame.Surface((self.rect.width, self.rect.height), pygame.SRCALPHA)
            overlay.fill((255, 200, 100))  # Arancione chiaro 
            screen.blit(overlay, self.rect.topleft)

class ShootingMonster(Monster):
    def __init__(self, x, y):
        super().__init__(x, y, health=4, damage=1)
        self.image = pygame.Surface((100, 100))
        self.image.fill((128, 0, 128))  # Viola per il mostro che spara
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.health = 20
        self.damage = 1
        # Coordinate float per movimento fluido
        self.float_x = float(x)
        self.float_y = float(y)
        # Timer per lo sparo normale
        self.shoot_timer = 0
        self.shoot_cooldown = 21  # Spara ogni 0.35 secondi (21 frame a 60 FPS)
        # Timer per l'attacco speciale (cerchio di proiettili)
        self.special_attack_timer = 0
        self.special_attack_cooldown = 300  # Ogni 5 secondi (300 frame a 60 FPS)
        # Timer per il secondo attacco speciale (linee che dividono lo schermo)
        self.special_attack2_timer = 0
        self.special_attack2_cooldown = 420  # Ogni 7 secondi (420 frame a 60 FPS)

    def move_towards_player(self, player):
        if self.float_x < player.rect.x:
            self.float_x += 0.7
        elif self.float_x > player.rect.x:
            self.float_x -= 0.7

        if self.float_y < player.rect.y:
            self.float_y += 0.7
        elif self.float_y > player.rect.y:
            self.float_y -= 0.7
        
        # Aggiorna le coordinate del rect
        self.rect.x = int(self.float_x)
        self.rect.y = int(self.float_y)
    
    def attack(self, player):
        player.health -= self.damage
        player.iframe_timer = player.iframe_duration
        if player.health < 0:
            player.health = 0

    def take_damage(self, damage):
        self.health -= damage
        self.timer = 10  # Attiva il cambio colore per 10 frame
        if self.health <= 0:
            self.kill()  # Rimuovi il mostro se la salute è 0 o meno
    
    def update(self):
        # Aggiorna il timer del cambio colore
        if self.timer > 0:
            self.timer -= 1
        # Aggiorna il timer dello sparo normale
        if self.shoot_timer > 0:
            self.shoot_timer -= 1
        # Aggiorna il timer dell'attacco speciale
        if self.special_attack_timer > 0:
            self.special_attack_timer -= 1
        # Aggiorna il timer del secondo attacco speciale
        if self.special_attack2_timer > 0:
            self.special_attack2_timer -= 1
    
    def shoot(self, player):
        if self.shoot_timer <= 0:
            # Calcola la direzione verso il giocatore
            import math
            dx = player.rect.centerx - self.rect.centerx
            dy = player.rect.centery - self.rect.centery
            distance = math.sqrt(dx**2 + dy**2)
            
            if distance > 0:
                # Normalizza la direzione
                direction = (dx / distance, dy / distance)
                # Resetta il timer
                self.shoot_timer = self.shoot_cooldown
                return direction
        return None
    
    def special_attack(self):
        
        if self.special_attack_timer <= 0:
            import math
            directions = []
            num_projectiles = 20
            
            # Crea 20 direzioni distribuite uniformemente in cerchio
            for i in range(num_projectiles):
                angle = (2 * math.pi * i) / num_projectiles
                direction = (math.cos(angle), math.sin(angle))
                directions.append(direction)
            
            # Resetta il timer
            self.special_attack_timer = self.special_attack_cooldown
            return directions
        return []
    
    def special_attack2(self, screen_width=1540, screen_height=900):
        
        if self.special_attack2_timer <= 0:
            projectiles_data = []  # Lista di (posizione_x, posizione_y, direzione)
            num_projectiles_horizontal = 10  # Proiettili per sinistra e destra
            num_projectiles_vertical = 15  # Proiettili per alto e basso
            
            # Linea verticale che spara a destra
            spacing_right = screen_height / num_projectiles_horizontal
            for i in range(num_projectiles_horizontal):
                y_pos = i * spacing_right
                # Proiettili che vanno a destra
                projectiles_data.append((self.rect.centerx, y_pos, (1, 0)))
            
            # Linea verticale che spara a sinistra
            spacing_left = screen_height / num_projectiles_horizontal
            for i in range(num_projectiles_horizontal):
                y_pos = i * spacing_left
                # Proiettili che vanno a sinistra
                projectiles_data.append((self.rect.centerx, y_pos, (-1, 0)))
            
            # Linea orizzontale che spara in basso
            spacing_down = screen_width / num_projectiles_vertical
            for i in range(num_projectiles_vertical):
                x_pos = i * spacing_down
                # Proiettili che vanno in basso
                projectiles_data.append((x_pos, self.rect.centery, (0, 1)))
            
            # Linea orizzontale che spara in alto
            spacing_up = screen_width / num_projectiles_vertical
            for i in range(num_projectiles_vertical):
                x_pos = i * spacing_up
                # Proiettili che vanno in alto
                projectiles_data.append((x_pos, self.rect.centery, (0, -1)))
            
            # Resetta il timer
            self.special_attack2_timer = self.special_attack2_cooldown
            return projectiles_data
        return []
    
    def draw (self, screen):
        #quando viene danneggiato cambia colore diventando rosso chiaro con la stessa logica del giocatore
        screen.blit(self.image, self.rect)
        if self.timer > 0:
            overlay = pygame.Surface((self.rect.width, self.rect.height), pygame.SRCALPHA)
            overlay.fill((255, 200, 100))  # Arancione chiaro 
            screen.blit(overlay, self.rect.topleft)

        