from logica import (
    LONGITUD_PALABRA,
    VERDE,
    AMARILLO,
    GRIS,
    evaluar_intento,
    actualizar_teclado,
    es_victoria,
)
# Al iniciar partida:
secreta = "PERLA"  # Vendrá de tu palabras.py
intentos_realizados = []
estado_teclado = {}

# Cuando el usuario presione ENTER con una palabra válida de 5 letras:
resultado = evaluar_intento(intento_actual, secreta)
intentos_realizados.append(resultado)
estado_teclado = actualizar_teclado(estado_teclado, resultado)

if es_victoria(resultado):
    estado_juego = "GANO"
elif len(intentos_realizados) == 6:
    estado_juego = "PERDIO"