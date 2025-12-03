import pygame
from components.ventanas import dibujar_ventana

# Colores de la escuela
COLOR_EDIFICIO = (180, 160, 140)
COLOR_TECHO = (150, 80, 60)
COLOR_TECHO_DETALLE = (130, 70, 50)
COLOR_VENTANA = (180, 220, 255)
COLOR_MARCO = (80, 60, 40)
COLOR_PUERTA = (100, 60, 30)
COLOR_PUERTA_BORDE = (80, 50, 20)
COLOR_MANILLA = (200, 180, 50)
COLOR_LETRERO = (200, 200, 100)
COLOR_LETRERO_BORDE = (120, 100, 40)
COLOR_ASTA = (120, 100, 80)
COLOR_BANDERA = (200, 50, 50)
COLOR_BORDES = (100, 80, 60)

def dibujar_escuela(pantalla, x=100, y=170, fase=0):
    # Edificio principal (más ancho)
    pygame.draw.rect(pantalla, COLOR_EDIFICIO, (x, y, 400, 180))

    # Textura de ladrillos
    for yy in range(y, y+180, 12):
        for xx in range(x, x+400, 20):
            offset = 0 if ((yy-y) // 12) % 2 == 0 else 10
            pygame.draw.rect(pantalla, (170, 150, 130), (xx + offset, yy, 18, 8), 1)

    # Techo principal
    pygame.draw.rect(pantalla, COLOR_TECHO, (x-10, y-25, 420, 25))
    pygame.draw.rect(pantalla, COLOR_TECHO_DETALLE, (x-10, y-30, 420, 5))

    # Alas laterales
    pygame.draw.rect(pantalla, COLOR_EDIFICIO, (x-70, y+40, 70, 140))
    pygame.draw.rect(pantalla, COLOR_TECHO, (x-75, y+30, 80, 10))
    pygame.draw.rect(pantalla, COLOR_EDIFICIO, (x+400, y+40, 70, 140))
    pygame.draw.rect(pantalla, COLOR_TECHO, (x+395, y+30, 80, 10))

    # Ventanas
    for fila in range(3):
        for col in range(7):
            xx = x+25 + col * 50
            yy = y+25 + fila * 45
            dibujar_ventana(pantalla, xx, yy, 35, 30, fase)

    # Puerta
    pygame.draw.rect(pantalla, COLOR_PUERTA, (x+175, y+120, 50, 60))
    pygame.draw.rect(pantalla, COLOR_PUERTA_BORDE, (x+175, y+120, 50, 60), 3)
    pygame.draw.circle(pantalla, COLOR_MANILLA, (x+200, y+150), 4)

    # Letrero
    pygame.draw.rect(pantalla, COLOR_LETRERO, (x+160, y-25, 80, 20))
    pygame.draw.rect(pantalla, COLOR_LETRERO_BORDE, (x+160, y-25, 80, 20), 2)

    # Asta y bandera animada
    pygame.draw.rect(pantalla, COLOR_ASTA, (x+400, y-25, 5, 60))
    bandera_x = x+405 + (pygame.time.get_ticks() // 100) % 3
    pygame.draw.polygon(pantalla, COLOR_BANDERA, [
        (bandera_x, y-20),
        (bandera_x + 25, y-15),
        (bandera_x, y-10)
    ])

    # Bordes
    pygame.draw.rect(pantalla, COLOR_BORDES, (x, y, 400, 180), 3)
    pygame.draw.rect(pantalla, COLOR_BORDES, (x-70, y+40, 70, 140), 3)
    pygame.draw.rect(pantalla, COLOR_BORDES, (x+400, y+40, 70, 140), 3)
