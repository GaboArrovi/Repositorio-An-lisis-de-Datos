notas = [("Ana", 80), ("Beto", 55), ("Carla", 92), ("Dani", 68)]
contador = {}
for nombre, nota in notas:
    clave = "aprueba" if nota >= 70 else "no aprueba"
    contador[clave] = contador.get(clave, 0) + 1
print(contador)

registro = ["Ana", 80]
registro[1] = 90
print(registro)