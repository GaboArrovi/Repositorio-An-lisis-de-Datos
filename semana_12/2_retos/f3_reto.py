"""FILTRO 3 · RETO — Su propio año
Cargue el CSV en datos y cree:

  MI_ANIO              su año de nacimiento (número entre 1950 y 2024)
  desde_mi_anio        registros desde MI_ANIO en adelante (incluido)
  muchas_defunciones   registros con más de 25000 defunciones
  registro_MI_ANIO        el registro del año MI_ANIO

Muestre cada tabla y su cantidad de filas.
RESULTADO ESPERADO: muchas_defunciones tiene 5 filas.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r3
"""

# Escriba TODO su código debajo de esta línea

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(DATOS)

MI_ANIO = 1998
print("Mi año de nacimiento:", MI_ANIO)

filtro = datos["Año"] >= MI_ANIO
desde_mi_anio = (datos[filtro])
print(desde_mi_anio, f"\nCantidad de registro desde {MI_ANIO} en adelante: ", len(desde_mi_anio))
registro_MI_ANIO = (datos["Año"] == MI_ANIO)

filtro = datos["Defunciones"] >= 25000
muchas_defunciones = datos[filtro]

print(desde_mi_anio, "\nRegistros desde mi año en adelante:", len(desde_mi_anio))
print(muchas_defunciones, "\nDefunciones con más de 2500:", len(muchas_defunciones))
print(registro_MI_ANIO, "\nCantidad de registros:", len(registro_MI_ANIO))