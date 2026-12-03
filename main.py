import random
import sys
import pygame

from logica import (
    evaluar_intento,
    actualizar_teclado,
    es_victoria,
)
from ui import (
    FILAS,
    COLS,
    inicializar_ventana,
    leer_accion,
    dibujar_juego,
)

PALABRAS = (
    "PERRO GATOS CASAS LIBRO MESAS SILLA PLAYA NUBES FUEGO TIGRE LIMON "
    "PLATO CALLE MUNDO VERDE NEGRO TARDE NOCHE AMIGO FELIZ JUEGO RADIO "
    "CARTA SUEÑO CIELO PLUMA RELOJ BARCO PUNTO AVION SALSA PIANO QUESO "
    "ARBOL ARENA BARRO BRAZO CABLE CABRA CAMPO CANTO CERRO CLASE CLAVE "
    "COCHE COLOR CORTE CREMA DULCE ENERO ERROR FAUNA FIBRA FIRMA FLOTA "
    "FRUTA GENTE GLOBO GOLPE GRANO GRUPO HUEVO HUMOR JOVEN LAPIZ LECHE "
    "LLAVE LLENO LUGAR MADRE MANGO MARCO MENTE METRO MONTE NIEVE NORTE "
    "NUEVO ORDEN PADRE PAPEL PARED PASEO PASTA PATIO PECHO PERLA PESCA "
    "PIEZA PISOS PLAZA POBRE PODER POEMA POLVO PRADO RAMPA REINA ROBLE"
).split()


def main():
    pantalla = inicializar_ventana()
    secreta = random.choice(PALABRAS)
    intentos_realizados = []
    intento_actual = ""
    estado_teclado = {}
    mensaje = ""
    mensaje_hasta = 0
    estado_juego = "JUGANDO"

    while True:
        for evento in pygame.event.get():
            accion = leer_accion(evento)
            if accion is None:
                continue
            if accion[0] == "salir":
                pygame.quit()
                sys.exit()

            if estado_juego != "JUGANDO":
                if accion[0] == "enter":
                    secreta = random.choice(PALABRAS)
                    intentos_realizados = []
                    intento_actual = ""
                    estado_teclado = {}
                    mensaje = ""
                    estado_juego = "JUGANDO"
                continue

            if accion[0] == "letra" and len(intento_actual) < COLS:
                intento_actual += accion[1]
            elif accion[0] == "borrar":
                intento_actual = intento_actual[:-1]
            elif accion[0] == "enter":
                if len(intento_actual) < COLS:
                    mensaje = "Faltan letras"
                    mensaje_hasta = pygame.time.get_ticks() + 1500
                    continue
                if intento_actual not in PALABRAS:
                    mensaje = "No está en la lista"
                    mensaje_hasta = pygame.time.get_ticks() + 1500
                    continue

                resultado = evaluar_intento(intento_actual, secreta)
                intentos_realizados.append(resultado)
                estado_teclado = actualizar_teclado(estado_teclado, resultado)

                if es_victoria(resultado):
                    estado_juego = "GANO"
                elif len(intentos_realizados) == FILAS:
                    estado_juego = "PERDIO"
                    mensaje = "La palabra era " + secreta
                    mensaje_hasta = pygame.time.get_ticks() + 6000
                intento_actual = ""

        if mensaje and pygame.time.get_ticks() > mensaje_hasta:
            mensaje = ""

        dibujar_juego(pantalla, intentos_realizados, intento_actual, estado_teclado, mensaje, estado_juego)
        pygame.display.flip()


if __name__ == "__main__":
    main()