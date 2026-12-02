LONGITUD_PALABRA = 5
VERDE = "verde"
AMARILLO = "amarillo"
GRIS = "gris"
_PRIORIDAD = (GRIS, AMARILLO, VERDE)

def evaluar_intento(intento: str, secreta: str) -> list[tuple[str, str]]:
  intento = intento.strip().upper()
  secreta = secreta.strip().upper()
  estados = [GRIS] * LONGITUD_PALABRA
  disponibles = list(secreta)

  for i in range(LONGITUD_PALABRA):
    if intento[i] == secreta[i]:
      estados[i] = VERDE
      disponibles[i] = ""

  for i in range(LONGITUD_PALABRA):
    if estados[i] != VERDE and intento[i] in disponibles:
      estados[i] = AMARILLO
      disponibles[disponibles.index(intento[i])] = ""

  resultado = []
  for i in range(LONGITUD_PALABRA):
    resultado.append((intento[i], estados[i]))

  return resultado

def actualizar_teclado(estado_teclado: dict[str, str], resultado: list[tuple[str, str]]) -> dict[str, str]:
  nuevo = dict(estado_teclado)
  for letra, estado in resultado:
    if letra not in nuevo or _PRIORIDAD.index(estado) > _PRIORIDAD.index(nuevo[letra]):
      nuevo[letra] = estado

  return nuevo

def _todos_verdes(resultado, i):
  if i == len(resultado):
    return True

  return resultado[i][1] == VERDE and _todos_verdes(resultado, i + 1)

def es_victoria(resultado: list[tuple[str, str]]) -> bool:
  return len(resultado) == LONGITUD_PALABRA and _todos_verdes(resultado, 0)

if __name__ == "__main__":
  r = evaluar_intento("PERRO", "PERRO")
  assert r == [("P", VERDE), ("E", VERDE), ("R", VERDE), ("R", VERDE), ("O", VERDE)]
  assert es_victoria(r)

  r = evaluar_intento("MUNDO", "ELFAS")
  assert r == [("M", GRIS), ("U", GRIS), ("N", GRIS), ("D", GRIS), ("O", GRIS)]
  assert not es_victoria(r)
  assert not es_victoria([])

  r = evaluar_intento("CARRO", "PERRO")
  assert r == [("C", GRIS), ("A", GRIS), ("R", VERDE), ("R", VERDE), ("O", VERDE)]

  r = evaluar_intento("ARRAS", "PERLA")
  assert r == [("A", AMARILLO), ("R", GRIS), ("R", VERDE), ("A", GRIS), ("S", GRIS)]

  r = evaluar_intento("SALSA", "CASAS")
  assert r == [("S", AMARILLO), ("A", VERDE), ("L", GRIS), ("S", AMARILLO), ("A", AMARILLO)]

  r = evaluar_intento("AMORR", "PERRO")
  assert r == [("A", GRIS), ("M", GRIS), ("O", AMARILLO), ("R", VERDE), ("R", AMARILLO)]

  r = evaluar_intento("ABEJA", "ALEGA")
  assert r == [("A", VERDE), ("B", GRIS), ("E", VERDE), ("J", GRIS), ("A", VERDE)]

  assert actualizar_teclado({"R": AMARILLO}, [("R", GRIS)]) == {"R": AMARILLO}
  assert actualizar_teclado({"R": AMARILLO}, [("R", VERDE)]) == {"R": VERDE}
  assert actualizar_teclado({"A": VERDE}, [("A", GRIS)]) == {"A": VERDE}
  assert actualizar_teclado({"E": GRIS}, [("E", AMARILLO)]) == {"E": AMARILLO}

  original = {"A": VERDE}
  actualizar_teclado(original, [("E", GRIS)])
  assert original == {"A": VERDE}
