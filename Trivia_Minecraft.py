def verifyName(name):
    if len(name) < 2:
        raise ValueError("Error debe tener al menos 2 caracteres.")
    if not isinstance(name, str):
        raise ValueError("Nombre debe ser string.")

jugador_en_lista = False
ruta_jugadores = "Jugadores.csv"
ruta_Preguntas = "Preguntas.csv"

def registro(path_jugadores, ultima_posicion):
    nombre = input("Introduce tu nombre: ").lower()
    verifyName(nombre)
    existe = False
    with open(path_jugadores, "r", encoding="latin") as f:
        lineas = f.readlines()
        for linea in lineas[1:]:
            datos = linea.strip().split(",")
            if datos and nombre == datos[0].lower():
                existe = True
                print(f"Bienvenido de nuevo, {nombre}")
                opt = input("¿Qué quieres hacer?\na) continuar\tb) reiniciar\n>> ").lower()
                if opt == "a":
                    return nombre, int(datos[3])
                if opt == "b":
                    return nombre, 0
                else:
                    print("Opción incorrecta")
        if not existe:
            with open(path_jugadores, "a") as f:
                f.write(f"{nombre},0,0,0,0")
                return nombre,  0
    return nombre, ultima_posicion

def mostrar_ranking(path_jugadores):
    with open(path_jugadores, "r") as f:
        lineas = f.readlines()
        print("RANKING:")
        for linea in lineas[1:]:
            datos = linea.strip().split(",")
            if len(datos) < 5:
                continue
            nombre = datos[0]
            ranking = datos[4]
            print(f"{nombre} --> {ranking}")


def guardar_progreso(path, nombre, aciertos, fallos, ultima_posicion):
    with open(path, "r", encoding="latin") as f:
        lineas = f.readlines()

    for i in range(1, len(lineas)):
        datos = lineas[i].strip().split(",")
        if datos[0] == nombre:
            ranking = f"{aciertos}/{fallos}"
            lineas[i] = f"{nombre},{aciertos},{fallos},{ultima_posicion},{ranking}\n"

    with open(path, "w", encoding="latin") as f:
        f.writelines(lineas)

def Game(path_pregunta, path_jugadores):
    with open(path_pregunta, "r", encoding="latin") as f:
        linea = f.readline()
        linea = f.readline()
        ultima_posicion = 0
        aciertos = 0
        fallos = 0
        jugando = True
        nombre, ultima_posicion = registro(path_jugadores, ultima_posicion)
        for i in range(ultima_posicion):
            f.readline()
            linea = f.readline()
        while linea and jugando:
            tupla = linea.split(",")
            print(f"Pregunta {ultima_posicion + 1}: ¿{tupla[1]} ('s' para terminar)")
            print(f"a) {tupla[2]}\tb) {tupla[3]}")
            print(f"c) {tupla[4]}\td) {tupla[5]}")

            rpta = input(">> ").lower()

            if rpta in ["a", "b", "c", "d", "s"]:
                if rpta == "a":
                    if tupla[2].lower() == tupla[6].lower().strip():
                        aciertos += 1
                    else:
                        fallos += 1
                if rpta == "b":
                    if tupla[3].lower() == tupla[6].lower().strip():
                        aciertos += 1
                    else:
                        fallos += 1
                if rpta == "c":
                    if tupla[4].lower() == tupla[6].lower().strip():
                        aciertos += 1
                    else:
                        fallos += 1
                if rpta == "d":
                    if tupla[5].lower() == tupla[6].lower().strip():
                        aciertos += 1
                    else:
                        fallos += 1
                if rpta == "s":
                    jugando = False
                ultima_posicion += 1
                guardar_progreso(path_jugadores, nombre, aciertos, fallos, ultima_posicion)
                linea = f.readline()
            else:
                print("Opción incorrecta, vuelve a intentarlo.")


Game(ruta_Preguntas, ruta_jugadores)
mostrar_ranking(ruta_jugadores)

