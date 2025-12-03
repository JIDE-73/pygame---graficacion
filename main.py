import pygame
import sys

from components.escena import dibujar_escena
from components.escuela import dibujar_escuela
from components.casa import dibujar_casa
from components.edificio import dibujar_edificio
from components.panel import dibujar_panel_solar

pygame.init()
pantalla = pygame.display.set_mode((1500, 400))
clock = pygame.time.Clock()

# Estado para animación (día/noche)
estado = {'t': 0}

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Actualizar tiempo de la escena
    estado['t'] += 0.5  # velocidad de cambio

    # Calcular fase actual para las ventanas
    vel = 0.007  # Debe coincidir con el de dibujar_escena
    t_total = estado['t'] * vel
    fase = int(t_total) % 4

    # Dibujar escena (fondo)
    dibujar_escena(pantalla, estado)

    # 3️Dibujar objetos encima (con posiciones y fase)
    dibujar_escuela(pantalla, x=100, y=170, fase=fase)
    dibujar_casa(pantalla, x=600, y=230, fase=fase)
    dibujar_edificio(pantalla, x=1120, y=100, fase=fase)

    # Dibujar 5 paneles solares alineados
    for i in range(5):
        dibujar_panel_solar(pantalla, x=820 + i*60, y=290)
        

    pygame.display.flip()
    clock.tick(60)
