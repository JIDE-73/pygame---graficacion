import pygame

# Colores estilo pixel-art
COLOR_BASE = (60, 60, 60)
COLOR_PANEL = (40, 80, 150)
COLOR_LINEAS = (25, 50, 100)
COLOR_BORDE = (20, 20, 20)
COLOR_SOPORTE = (80, 80, 80)

def dibujar_panel_solar(pantalla, x=420, y=260):
    # Soporte del panel
    pygame.draw.rect(pantalla, COLOR_SOPORTE, (x + 18, y + 10, 6, 25))
    pygame.draw.rect(pantalla, COLOR_BORDE, (x + 18, y + 10, 6, 25), 1)

    # Marco del panel
    panel_rect = pygame.Rect(x, y, 42, 18)
    pygame.draw.rect(pantalla, COLOR_PANEL, panel_rect)
    pygame.draw.rect(pantalla, COLOR_BORDE, panel_rect, 2)

    # Líneas internas del panel
    for i in range(1, 5):
        pygame.draw.line(
            pantalla,
            COLOR_LINEAS,
            (x + i * 8, y + 2),
            (x + i * 8, y + 16),
            2
        )

    # Borde inferior más oscuro
    pygame.draw.line(pantalla, COLOR_BORDE, (x, y + 17), (x + 42, y + 17), 2)
