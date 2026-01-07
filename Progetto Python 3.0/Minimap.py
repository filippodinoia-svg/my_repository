#Minimappa per visualizzare le stanze disponibili

import pygame

class Minimap:
    def __init__(self, x, y, cell_size=30):
        #creazione della minimappa
        self.x = x
        self.y = y
        self.cell_size = cell_size
        self.padding = 5
        
        # Colori
        self.color_current = (0, 255, 0)  # Verde per stanza corrente
        self.color_available = (100, 100, 100)  # Grigio per stanze disponibili
        self.color_unavailable = (30, 30, 30)  # Grigio scuro per stanze non disponibili
        self.color_border = (255, 255, 255)  # Bianco per i bordi
        
    def draw(self, screen, current_room, available_rooms):
        # il sistema della minimappa utilizza tuple per osservare che stanze sono disponibili alle quali puoi accedervi o non
        # Trova i limiti della griglia per centrare la mappa
        min_x = min(room[0] for room in available_rooms.keys())
        max_x = max(room[0] for room in available_rooms.keys())
        min_y = min(room[1] for room in available_rooms.keys())
        max_y = max(room[1] for room in available_rooms.keys())
        
        grid_width = max_x - min_x + 1
        grid_height = max_y - min_y + 1
        
        # Disegna un background semi-trasparente per la minimappa
        bg_width = grid_width * self.cell_size + self.padding * 2
        bg_height = grid_height * self.cell_size + self.padding * 2
        bg_surface = pygame.Surface((bg_width, bg_height))
        bg_surface.set_alpha(200)
        bg_surface.fill((0, 0, 0))
        screen.blit(bg_surface, (self.x - self.padding, self.y - self.padding))
        
        # Disegna tutte le celle della griglia
        for grid_y in range(min_y, max_y + 1):
            for grid_x in range(min_x, max_x + 1):
                room_pos = (grid_x, grid_y)
                
                # Calcola la posizione sullo schermo
                screen_x = self.x + (grid_x - min_x) * self.cell_size
                screen_y = self.y + (grid_y - min_y) * self.cell_size
                
                # Determina il colore in base allo stato della stanza
                if room_pos == current_room:
                    color = self.color_current
                elif room_pos in available_rooms:
                    color = self.color_available
                else:
                    color = self.color_unavailable
                
                # Disegna la cella
                rect = pygame.Rect(screen_x, screen_y, self.cell_size, self.cell_size)
                pygame.draw.rect(screen, color, rect)
                pygame.draw.rect(screen, self.color_border, rect, 2)
                
                # Segna la stanza corrente con un cerchio
                if room_pos == current_room:
                    center_x = screen_x + self.cell_size // 2
                    center_y = screen_y + self.cell_size // 2
                    pygame.draw.circle(screen, (255, 255, 0), (center_x, center_y), 8)
