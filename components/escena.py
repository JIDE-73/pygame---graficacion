import pygame
import math
import random

# --- COLORES BASE PARA LA TRANSICIÓN ---
DIA = (135, 206, 235)        # azul cielo
ATARDECER = (255, 170, 80)   # naranja
NOCHE = (15, 20, 60)         # azul noche
AMANECER = (255, 130, 80)    # naranja más rojizo

def interp(c1, c2, t):
    return (
        int(c1[0] + (c2[0] - c1[0]) * t),
        int(c1[1] + (c2[1] - c1[1]) * t),
        int(c1[2] + (c2[2] - c1[2]) * t)
    )

# --- ESTRELLAS ---
ANCHO = 1500
ALTO = 400
estrellas = [(random.randint(0, ANCHO), random.randint(0, ALTO//2)) for _ in range(200)]

def dibujar_escena(pantalla, estado):
    # estado: {'t': ...}
    vel = 0.007
    t_total = estado['t'] * vel
    fase = int(t_total) % 4
    t = t_total % 1

    # define el color del cielo según la fase
    if fase == 0:
        cielo = interp(DIA, ATARDECER, t)
    elif fase == 1:
        cielo = interp(ATARDECER, NOCHE, t)
    elif fase == 2:
        cielo = interp(NOCHE, AMANECER, t)
    else:
        cielo = interp(AMANECER, DIA, t)

    pantalla.fill(cielo)

    # --- SOL Y LUNA EN PIXEL ART ---
    pos = (t + fase) % 4
    # Ajusta el movimiento horizontal al ancho de pantalla
    x_sol = int(ANCHO - (pos * (ANCHO // 4)))
    x_luna = int((pos * (ANCHO // 4)))

    def arco(x):
        # Ajusta la altura del arco al alto de pantalla
        return int(ALTO * 6 - 80 * math.sin(x / 100))

    if fase in [0, 3]:
        pygame.draw.rect(pantalla, (255, 230, 100), (x_sol, arco(x_sol), 24, 24))
    if fase in [1, 2]:
        pygame.draw.rect(pantalla, (230, 230, 255), (x_luna, arco(x_luna), 20, 20))

    # --- ESTRELLAS SOLO EN LA NOCHE ---
    if fase in [1, 2]:
        for s in estrellas:
            pygame.draw.rect(pantalla, (255, 255, 255), (s[0], s[1], 2, 2))

    # --- SUELO PIXEL ART ---
    pygame.draw.rect(pantalla, (30, 80, 40), (0, int(ALTO*0.75), ANCHO, int(ALTO*0.25)))
    pygame.draw.rect(pantalla, (20, 60, 30), (0, int(ALTO*0.775), ANCHO, int(ALTO*0.225)))
