# Solucion del problema 1 del banco de problemas 
# Matriz de datos
# Empresa: System data Alex S.A
# [ID Cliente, Duración (segundos), Eventos Clics]

sesiones = [
    [101, 250, 12],
    [102, 45, 2],
    [103, 120, 5],
    [104, 200, 9],
    [105, 70, 1]
]

# Clasificar el compromiso 
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Generación del informe
print("=== INFORME DE COMPROMISO DE SESIONES ===\n")

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print(f"Cliente ID: {id_cliente} -> Compromiso: {clasificacion}")