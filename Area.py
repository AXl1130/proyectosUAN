"""
Archivo: area.py
Descripción: Calcula el área de rectángulos (largo * ancho) e imprime el resultado.
Para principiantes:
- La función calc_area(x, y) recibe dos números (float) y muestra el área.
- En la sección if __name__ == "__main__": se define una lista de tuplas llamada 'lotes'
  donde cada tupla es (largo, ancho). El programa itera esa lista y llama calc_area
  para cada par de valores.
Cómo ejecutar:
- Desde la terminal: python area.py
- Puedes cambiar o agregar tuplas en 'lotes' para calcular otras áreas.
"""

from typing import Iterable, Tuple


def calc_area(x: float, y: float) -> None:
    area = x * y
    print(f"x={x}, y={y} -> area={area}")


if __name__ == "__main__":
    # Usar tuplas (o listas) en vez de sets para mantener el orden y permitir indexación
    lotes: Iterable[Tuple[float, float]] = [(20, 10), (15, 5)]
    for largo, ancho in lotes:
        calc_area(largo, ancho)


