
import random
import sys
import unicodedata

import pygame
from logica import LONGITUD_PALABRA, VERDE, AMARILLO, GRIS

ANCHO, ALTO = 500, 740       #Tamaño de la ventana
FILAS, COLS = 6, LONGITUD_PALABRA  #Cantidad de filas y columnas

LADO = 62                    #Tamaño casillas
SEP = 6                      #separación de casillas
CUADRICULA_Y = 95            #Inicio primera fila

TECLA_ALTO = 56              #Altura de las teclas
TECLA_SEP = 6                #Separación entre teclas
TECLADO_Y = 530              #Inicio primera fila

#Colores de fondo, letras, casillas y teclado
FONDO = (18, 18, 19)
BLANCO = (255, 255, 255)
GRIS_TEXTO = (170, 170, 175)
BORDE_VACIO = (58, 58, 60)
BORDE_LLENO = (110, 110, 112)
TECLA_NORMAL = (129, 131, 132)
COLORES = {
    VERDE: (83, 141, 78),
    AMARILLO: (181, 159, 59),
    GRIS: (58, 58, 60),
}

FILAS_TECLADO = ["QWERTYUIOP", "ASDFGHJKLÑ", "*ZXCVBNM<"]

fuente_casilla = None
fuente_tecla = None
fuente_texto = None

def crear_teclas():
    teclas = []
    for i, fila in enumerate(FILAS_TECLADO):
        anchos = [64 if ch in "*<" else 42 for ch in fila]
        total = sum(anchos) + TECLA_SEP * (len(fila) - 1)
        x = (ANCHO - total) // 2
        y = TECLADO_Y + i * (TECLA_ALTO + TECLA_SEP)
        for ch, ancho in zip(fila, anchos):
            if ch == "*":
                texto, accion, letra = "ENTER", ("enter",), None
            elif ch == "<":
                texto, accion, letra = "<-", ("borrar",), None
            else:
                texto, accion, letra = ch, ("letra", ch), ch
            rect = pygame.Rect(x, y, ancho, TECLA_ALTO) # Crea un diccionario para cada letra
            teclas.append({"texto": texto, "accion": accion, "letra": letra, "rect": rect})
            x += ancho + TECLA_SEP
    return teclas

TECLAS = crear_teclas()

def normalizar(texto):
    # Mayúsculas y sin tildes, pero conservando la Ñ
    texto = texto.upper().replace("Ñ", "\0")
    texto = unicodedata.normalize("NFD", texto) #Separa la letra de su tilde
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    return texto.replace("\0", "Ñ")

def dibujar_casilla(pantalla, fila, col, letra, estado):
    #Estado: 'vacio', 'lleno' (letra sin evaluar), 'verde', 'amarillo' o 'gris'
    ancho_total = COLS * LADO + (COLS - 1) * SEP
    x = (ANCHO - ancho_total) // 2 + col * (LADO + SEP)
    y = CUADRICULA_Y + fila * (LADO + SEP)
    rect = pygame.Rect(x, y, LADO, LADO) #Crea la casilla

    #Según el estado dibuja formas, si aún no se envía solo dibuja el borde
    if estado in COLORES:
        pygame.draw.rect(pantalla, COLORES[estado], rect)
    elif estado == "lleno":
        pygame.draw.rect(pantalla, BORDE_LLENO, rect, 2)
    else:
        pygame.draw.rect(pantalla, BORDE_VACIO, rect, 2)
    if letra:
        img = fuente_casilla.render(letra, True, BLANCO)
        pantalla.blit(img, img.get_rect(center=rect.center))

def dibujar_cuadricula(pantalla, tablero, intento_actual):
    intentos_hechos = len(tablero)
    for fila in range(FILAS):
        for col in range(COLS):
            if fila < intentos_hechos:
                letra, estado = tablero[fila][col]
                dibujar_casilla(pantalla, fila, col, letra, estado)
            elif fila == intentos_hechos:
                if col < len(intento_actual):
                    dibujar_casilla(pantalla, fila, col, intento_actual[col], "lleno")
                else:
                    dibujar_casilla(pantalla, fila, col, "", "vacio")
            else:
                dibujar_casilla(pantalla, fila, col, "", "vacio")

def dibujar_teclado(pantalla, estado_teclado):
    for tecla in TECLAS:
        color = COLORES.get(estado_teclado.get(tecla["letra"]), TECLA_NORMAL)
        pygame.draw.rect(pantalla, color, tecla["rect"])
        img = fuente_tecla.render(tecla["texto"], True, BLANCO)
        pantalla.blit(img, img.get_rect(center=tecla["rect"].center))

def dibujar_mensaje(pantalla, mensaje):
    if mensaje:
        img = fuente_texto.render(mensaje, True, BLANCO)
        pantalla.blit(img, img.get_rect(center=(ANCHO // 2, 80)))

def dibujar_estado_juego(pantalla, estado_juego):
    if estado_juego == "GANO":
        texto = "¡Ganaste! Enter para jugar de nuevo"
    elif estado_juego == "PERDIO":
        texto = "Perdiste. Enter para jugar de nuevo"
    else:
        return
    img = fuente_texto.render(texto, True, GRIS_TEXTO)
    pantalla.blit(img, img.get_rect(center=(ANCHO // 2, 513)))

def dibujar_juego(pantalla, tablero, intento_actual, estado_teclado, mensaje, estado_juego):
    pantalla.fill(FONDO)
    titulo = fuente_casilla.render("WORDLE", True, BLANCO)
    pantalla.blit(titulo, titulo.get_rect(center=(ANCHO // 2, 35)))
    dibujar_cuadricula(pantalla, tablero, intento_actual)
    dibujar_estado_juego(pantalla, estado_juego)
    dibujar_teclado(pantalla, estado_teclado)
    dibujar_mensaje(pantalla, mensaje)

def inicializar_ventana(titulo="Wordle"):
    global fuente_casilla, fuente_tecla, fuente_texto
    pygame.init()
    pygame.display.set_caption(titulo)
    fuente_casilla = pygame.font.SysFont("arial", 34, bold=True)
    fuente_tecla = pygame.font.SysFont("arial", 18, bold=True)
    fuente_texto = pygame.font.SysFont("arial", 18, bold=True)
    return pygame.display.set_mode((ANCHO, ALTO))

def leer_accion(evento):
    """Convierte un evento en una acción:
    ("letra", "A"), ("borrar",), ("enter",), ("salir",) o None."""
    if evento.type == pygame.QUIT:
        return ("salir",)
    if evento.type == pygame.KEYDOWN:
        if evento.key == pygame.K_ESCAPE:
            return ("salir",)
        if evento.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
            return ("enter",)
        if evento.key == pygame.K_BACKSPACE:
            return ("borrar",)
        letra = normalizar(evento.unicode)
        if len(letra) == 1 and letra.isalpha():
            return ("letra", letra)
    if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
        for tecla in TECLAS:
            if tecla["rect"].collidepoint(evento.pos):
                return tecla["accion"]
    return None

