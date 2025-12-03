import pygame

def color_ventana_por_fase(fase):
    # 0: día, 1: atardecer, 2: noche, 3: amanecer
    if fase == 2:
        return (255, 255, 180)  # Amarillo cálido (noche)
    else:
        return (180, 220, 255)  # Azul claro (día/atardecer/amanecer)

def dibujar_ventana(pantalla, x, y, w, h, fase, marco_color=(80,60,40)):
    color = color_ventana_por_fase(fase)
    pygame.draw.rect(pantalla, color, (x, y, w, h))
    pygame.draw.rect(pantalla, marco_color, (x, y, w, h), 2)
    # Cruces interiores
    pygame.draw.line(pantalla, marco_color, (x, y + h//2), (x + w, y + h//2), 2)
    pygame.draw.line(pantalla, marco_color, (x + w//2, y), (x + w//2, y + h), 2)
