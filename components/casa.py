import pygame
from components.ventanas import dibujar_ventana

def dibujar_casa(pantalla, x=600, y=230, fase=0):
    # Sombra de la casa
    pygame.draw.polygon(pantalla, (80, 100, 120), [
        (x+10, y+150), (x+210, y+150), (x+180, y+120), (x+40, y+120)
    ])

    # Cuerpo de la casa
    pygame.draw.rect(pantalla, (200, 170, 130), (x, y, 200, 150))

    # Patrón de ladrillos
    for yy in range(y, y+150, 15):
        for xx in range(x, x+200, 25):
            offset = 0 if ((yy-y) // 15) % 2 == 0 else 12
            pygame.draw.rect(pantalla, (190, 160, 120),
                             (xx + offset, yy, 22, 12), 1)

    # Techo
    pygame.draw.polygon(pantalla, (120, 0, 0), [(x, y), (x+200, y), (x+100, y-70)])

    # Líneas de tejas
    for i in range(10):
        y_offset = y - i * 7
        width = 200 - i * 20
        x_start = x + i * 10
        pygame.draw.line(pantalla, (100, 0, 0),
                         (x_start, y_offset), (x_start + width, y_offset), 2)

    # Ventana izquierda
    dibujar_ventana(pantalla, x+20, y+20, 40, 35, fase)
    # Ventana derecha
    dibujar_ventana(pantalla, x+140, y+20, 40, 35, fase)

    # Puerta
    pygame.draw.rect(pantalla, (80, 40, 0), (x+75, y+60, 50, 90))
    pygame.draw.rect(pantalla, (60, 30, 0), (x+75, y+60, 50, 90), 3)

    # Pomo
    pygame.draw.circle(pantalla, (200, 180, 50), (x+100, y+105), 4)

    # Panel en la puerta
    pygame.draw.rect(pantalla, (70, 35, 0), (x+80, y+70, 40, 60), 2)

    # Chimenea
    pygame.draw.rect(pantalla, (180, 160, 140), (x+130, y-50, 25, 50))
    pygame.draw.rect(pantalla, (140, 120, 100), (x+130, y-50, 25, 50), 2)

    # Humo
    pygame.draw.ellipse(pantalla, (220, 220, 220), (x+135, y-65, 15, 10))
    pygame.draw.ellipse(pantalla, (240, 240, 240), (x+130, y-75, 20, 8))

    # Bordes
    pygame.draw.rect(pantalla, (100, 80, 60), (x, y, 200, 150), 3)
    pygame.draw.polygon(pantalla, (100, 0, 0), [(x, y), (x+200, y), (x+100, y-70)], 3)
