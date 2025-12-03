import pygame
from components.ventanas import dibujar_ventana

def dibujar_edificio(pantalla, x=1100, y=100, fase=0):
    
    # Edificio principal
    pygame.draw.rect(pantalla, (70, 70, 110), (x, y, 200, 250))
    
    # Detalle del techo
    pygame.draw.rect(pantalla, (50, 50, 80), (x, y-10, 200, 10))
    
    # Borde
    pygame.draw.rect(pantalla, (20, 20, 40), (x, y, 200, 250), 4)

    # Ventanas
    for yy in range(y+20, y+230, 50):
        for xx in range(x+20, x+160, 50):
            dibujar_ventana(pantalla, xx, yy, 30, 30, fase, marco_color=(30,30,50))
            pygame.draw.line(pantalla, (30, 30, 50), (xx, yy + 15), (xx + 30, yy + 15), 2)
            pygame.draw.line(pantalla, (30, 30, 50), (xx + 15, yy), (xx + 15, yy + 30), 2)

    # Puerta
    pygame.draw.rect(pantalla, (40, 40, 60), (x+80, y+220, 40, 30))
    pygame.draw.rect(pantalla, (20, 20, 30), (x+80, y+220, 40, 30), 2)
    pygame.draw.circle(pantalla, (200, 200, 100), (x+110, y+235), 3)

    # Líneas horizontales de arquitectura
    for yy in range(y+70, y+250, 50):
        pygame.draw.line(pantalla, (40, 40, 70), (x, yy), (x+200, yy), 2)
