#Progetto di Python di Filippo Di Noia 
#Versione 3.0, un piccolo gioco stile rpg realizzato con Pygame 

import pygame
import sys

# Creazione della finestra di gioco 

pygame.init()
WIDTH, HEIGHT = 1540, 900
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Gioco RPG di Philips Of Boring")
FPS = 60
font = pygame.font.SysFont("Arial", 30)

#colori 

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

#importazione degli altri file per il personaggio, mostri, minimappa, Proiettili ecc...

from Player import Player
from Monster import HeavyMonster, SpeedyMonster, ShootingMonster
from Menu import GameMenu
from Proiettile import Projectile, MonsterProjectile, FastProjectile
from Room import Room, Pickup
from Minimap import Minimap


# Funzione per mostrare la schermata di Game Over
def show_game_over(screen):
    #funzione per la schermata di game over
    font_large = pygame.font.SysFont("Arial", 74)
    font_small = pygame.font.SysFont("Arial", 40)
    
    game_over_options = ["Restart", "Exit"]
    selected = 0
    
    waiting = True
    while waiting:
        screen.fill(BLACK)
        
        # Testo Game Over
        game_over_text = font_large.render("GAME OVER", True, RED)
        game_over_rect = game_over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 100))
        screen.blit(game_over_text, game_over_rect)
        
        # Opzioni
        for i, option in enumerate(game_over_options):
            color = RED if i == selected else WHITE
            option_text = font_small.render(option, True, color)
            option_rect = option_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50 + i * 60))
            screen.blit(option_text, option_rect)
        
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "Exit"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    selected = (selected - 1) % len(game_over_options)
                elif event.key == pygame.K_DOWN:
                    selected = (selected + 1) % len(game_over_options)
                elif event.key == pygame.K_RETURN:
                    return game_over_options[selected]
    
    return "Exit"


# Funzione principale del gioco

def main():
    clock = pygame.time.Clock()
    
    #creazione del menu di gioco 
    menu = GameMenu(screen)
    in_menu = True
    
    # Loop del menu principale
    while in_menu:
        clock.tick(FPS)
        menu.draw()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            action = menu.handle_input(event)
            if action == "Start Game":
                in_menu = False
            elif action == "Exit":
                pygame.quit()
                sys.exit()

    
    # Inizializza il gioco dopo aver uscito dal menu
    player = Player(WIDTH // 2, HEIGHT // 2)
    
    # Sistema di Stanze basato sulle direzioni in cui vai trammite un dizionario
    
    rooms = {
        (0, 0): Room(WIDTH, HEIGHT),    # Centro
        (0, -1): Room(WIDTH, HEIGHT),   # Nord
        (0, 1): Room(WIDTH, HEIGHT),    # Sud
        (-1, 0): Room(WIDTH, HEIGHT),   # Ovest
        (1, 0): Room(WIDTH, HEIGHT),    # Est
        (0, 2): Room(WIDTH, HEIGHT),    # Sud Estra
    }
    
    # Aggiungi i nuovi mostri alle stanze
    # Stanza Centro - Mix di mostri
    rooms[(0, 0)].monsters.add(SpeedyMonster(300, 300))
    rooms[(0, 0)].monsters.add(HeavyMonster(500, 500))
    
    # Stanza Nord - BOSS ROOM con ShootingMonster
    rooms[(0, -1)].monsters.empty()  
    rooms[(0, -1)].monsters.add(ShootingMonster(WIDTH // 2, HEIGHT // 2))  
    
    # Stanza Sud - Più HeavyMonster
    rooms[(0, 1)].monsters.add(HeavyMonster(300, 200))
    rooms[(0, 1)].monsters.add(HeavyMonster(800, 400))
    rooms[(0, 1)].monsters.add(SpeedyMonster(600, 600))
    
    # Stanza Ovest - Più SpeedyMonster
    rooms[(-1, 0)].monsters.add(SpeedyMonster(250, 250))
    rooms[(-1, 0)].monsters.add(SpeedyMonster(600, 500))
    rooms[(-1, 0)].monsters.add(SpeedyMonster(900, 300))
    
    # Stanza Est - Mix vario
    rooms[(1, 0)].monsters.add(HeavyMonster(400, 300))
    rooms[(1, 0)].monsters.add(SpeedyMonster(700, 500))
    rooms[(1, 0)].monsters.add(HeavyMonster(200, 600))
    
    # Stanza Sud Extra - Preparazione al boss
    rooms[(0, 2)].monsters.add(HeavyMonster(300, 300))
    rooms[(0, 2)].monsters.add(HeavyMonster(800, 300))
    rooms[(0, 2)].monsters.add(SpeedyMonster(500, 500))
    rooms[(0, 2)].monsters.add(SpeedyMonster(700, 200))
    
    
    from Room import Pickup
    rooms[(0, 2)].pickups.add(Pickup((WIDTH // 2, HEIGHT // 2), 'fast'))
    
    current_room = (0, 0)  # Stanza attuale
    monsters = rooms[current_room].monsters
    pickups = rooms[current_room].pickups
    projectiles = pygame.sprite.Group()  # Gruppo per i proiettili del giocatore
    monster_projectiles = pygame.sprite.Group()  # Gruppo per i proiettili dei mostri
    
    # Crea la minimappa (posizionata in alto a destra)
    minimap = Minimap(WIDTH - 150, 50, cell_size=30)
    
    all_sprites = pygame.sprite.Group()
    all_sprites.add(player)
    all_sprites.add(monsters)
    all_sprites.add(pickups)

    running = True
    while running:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            # Rileva quando il tasto Z viene premuto per cambiare arma
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_z:
                    player.switch_weapon()

        # Gestisce il movimento del giocatore
        player.move()
        
        # Sparo continuo tenendo premuto X
        keys = pygame.key.get_pressed()
        if keys[pygame.K_x]:
            new_projectiles = player.shoot(Projectile, FastProjectile, monsters)
            projectiles.add(new_projectiles)
        
        player.update()  # Aggiorna timer degli iframe
        
        # Aggiorna i mostri (timer del cambio colore)
        monsters.update()
        
        # Aggiorna i proiettili
        projectiles.update()
        monster_projectiles.update()  # Aggiorna anche i proiettili dei mostri
        
        # Controlla se il player esce dai bordi e cambia stanza
        # Non permettere di uscire dalla stanza del boss
        if current_room != (0, -1):  
            if player.rect.right < 0:  
                new_room = (current_room[0] - 1, current_room[1])
                if new_room in rooms:
                    current_room = new_room
                    monsters = rooms[current_room].monsters
                    pickups = rooms[current_room].pickups
                    player.rect.right = WIDTH - 10
                    # Aggiorna il gruppo dei mostri per i proiettili
                    for projectile in projectiles:
                        projectile.monsters_group = monsters
            
            elif player.rect.left > WIDTH:  # Esce a destra
                new_room = (current_room[0] + 1, current_room[1])
                if new_room in rooms:
                    current_room = new_room
                    monsters = rooms[current_room].monsters
                    pickups = rooms[current_room].pickups
                    player.rect.left = 10
                    # Aggiorna il gruppo dei mostri per i proiettili
                    for projectile in projectiles:
                        projectile.monsters_group = monsters
            
            elif player.rect.bottom < 0:  # Esce in alto
                new_room = (current_room[0], current_room[1] - 1)
                if new_room in rooms:
                    current_room = new_room
                    monsters = rooms[current_room].monsters
                    pickups = rooms[current_room].pickups
                    player.rect.bottom = HEIGHT - 10
                    # Aggiorna il gruppo dei mostri per i proiettili
                    for projectile in projectiles:
                        projectile.monsters_group = monsters
            
            elif player.rect.top > HEIGHT:  # Esce in basso
                new_room = (current_room[0], current_room[1] + 1)
                if new_room in rooms:
                    current_room = new_room
                    monsters = rooms[current_room].monsters
                    pickups = rooms[current_room].pickups
                    player.rect.top = 10
                    # Aggiorna il gruppo dei mostri per i proiettili
                    for projectile in projectiles:
                        projectile.monsters_group = monsters
        else:
            # Nella stanza del boss - blocca il player ai bordi
            if player.rect.left < 0:
                player.rect.left = 0
            if player.rect.right > WIDTH:
                player.rect.right = WIDTH
            if player.rect.top < 0:
                player.rect.top = 0
            if player.rect.bottom > HEIGHT:
                player.rect.bottom = HEIGHT

        # Aggiornamento della logica del gioco
        for monster in monsters:
            monster.move_towards_player(player)
            # Se è uno ShootingMonster, fallo sparare
            if isinstance(monster, ShootingMonster):
                # Sparo normale
                direction = monster.shoot(player)
                if direction:
                    projectile = MonsterProjectile(
                        monster.rect.centerx, 
                        monster.rect.centery, 
                        direction, 
                        player, 
                        speed=5
                    )
                    monster_projectiles.add(projectile)
                
                # Attacco speciale - cerchio di proiettili
                directions = monster.special_attack()
                for direction in directions:
                    projectile = MonsterProjectile(
                        monster.rect.centerx, 
                        monster.rect.centery, 
                        direction, 
                        player, 
                        speed=5
                    )
                    monster_projectiles.add(projectile)
                
                # Secondo attacco speciale - linee che dividono lo schermo
                projectiles_data = monster.special_attack2(WIDTH, HEIGHT)
                for proj_data in projectiles_data:
                    x_pos, y_pos, direction = proj_data
                    projectile = MonsterProjectile(
                        x_pos, 
                        y_pos, 
                        direction, 
                        player, 
                        speed=7
                    )
                    monster_projectiles.add(projectile)
            # Controlla collisione e attacca solo se non invincibile
            if abs(monster.rect.x - player.rect.x) < 50 and abs(monster.rect.y - player.rect.y) < 50:
                player.take_damage(monster.damage)
        
        # Controlla collisioni con i pickup
        hit_pickups = pygame.sprite.spritecollide(player, pickups, True)
        for pickup in hit_pickups:
            if pickup.kind == 'fast':
                player.activate_green_weapon()
        
        # Controlla se il player è morto
        if player.health <= 0:
            choice = show_game_over(screen)
            if choice == "Restart":
                main()  # Riavvia il gioco
                return
            else:
                running = False

        # Disegno di tutto
        screen.fill(BLACK)
        # Disegna mostri con il metodo personalizzato (per il cambio colore)
        for monster in monsters:
            monster.draw(screen)
        pickups.draw(screen)
        projectiles.draw(screen)  # Disegna i proiettili del giocatore
        monster_projectiles.draw(screen)  # Disegna i proiettili dei mostri
        # Disegna il player con effetto lampeggiante
        player.draw(screen)
        
# Disegno della barra della salute del giocatore
        health_bar_width = 200
        health_bar_height = 20
        health_ratio = player.health / 5
        pygame.draw.rect(screen, RED, (10, 10, health_bar_width, health_bar_height))
        pygame.draw.rect(screen, GREEN, (10, 10, health_bar_width * health_ratio, health_bar_height))
        
        # Disegna la boss bar se nella stanza del boss
        if current_room == (0, -1):
            # Trova il boss ShootingMonster
            boss = None
            for monster in monsters:
                if isinstance(monster, ShootingMonster):
                    boss = monster
                    break
            
            if boss and boss.alive():
                # Disegna la boss bar in fondo al centro schermo
                boss_bar_width = 400
                boss_bar_height = 30
                boss_bar_x = (WIDTH - boss_bar_width) // 2
                boss_bar_y = HEIGHT - 50
                
                # Barra rossa di sfondo
                pygame.draw.rect(screen, RED, (boss_bar_x, boss_bar_y, boss_bar_width, boss_bar_height))
                # Barra verde della salute
                boss_health_ratio = boss.health / 20  # Il boss ha 20 salute
                pygame.draw.rect(screen, GREEN, (boss_bar_x, boss_bar_y, boss_bar_width * boss_health_ratio, boss_bar_height))
                # Bordo bianco
                pygame.draw.rect(screen, WHITE, (boss_bar_x, boss_bar_y, boss_bar_width, boss_bar_height), 2)
                
                # Testo "BOSS"
                boss_font = pygame.font.SysFont("Arial", 20)
                boss_text = boss_font.render(f"BOSS - HP: {max(0, boss.health)}/20", True, WHITE)
                boss_text_rect = boss_text.get_rect(center=(WIDTH // 2, boss_bar_y + boss_bar_height // 2))
                screen.blit(boss_text, boss_text_rect)

        # Disegna la minimappa
        minimap.draw(screen, current_room, rooms)
        
        pygame.display.flip()

    pygame.quit()
    sys.exit()


# Avvio del gioco
if __name__ == "__main__":
    main()

