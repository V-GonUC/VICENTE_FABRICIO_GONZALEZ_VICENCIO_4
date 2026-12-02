def mostrarMenu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar cancion")
    print("2. Buscar Cancion")
    print("3. Eliminar canción")
    print("4. Actualizar favoritas")
    print("5. Mostrar canciones")
    print("6. Salir")
    print("=====================================")


validarOp = False
def leerOpcion():
    
    while validarOp == False:
        try:
            return int(input("Ingrese una opción del menú (1-6): "))
        except:
            print("Error: debe ingresar un número, no texto.")
            


def actualizarFavoritas(lista):
    for cancion in lista:
        if cancion["reproducciones"] >= 100:
            cancion["favorita"] = True
        else:
            cancion["favorita"] = False


def buscarCancion(lista, titulo):
    for i in range(len(lista)):
        if lista[i]["titulo"] == titulo:
            return i
    return -1


def validarTitulo(titulo):
    return len(titulo.strip()) 


def validarDuracion(duracion):
    return duracion > 0


def validarReproducciones(reproducciones):
    return reproducciones >= 0

def validarTitulo(titulo):
    return len(titulo.strip()) 

def agregarCancion(lista):
    titulo = input("Ingrese el titulo de la canción: ")
    if not validarTitulo(titulo):
        print("Error: el titulo no puede estar vacío ni ser solo espacios, "
               "La canción no fue registrada.")
        return

    try:
        duracion = int(input("Ingrese la duración de la canción en minutos: "))
    except:
        print("Error: los minutos deben ser un número entero. La canción no fue registrada.")
        return
    if not validarDuracion(duracion):
        print("Error: la duración debe ser un número entero mayor que 0. "
              "La canción no fue registrada.")
        return

    try:
        reproducciones = int(input("Ingrese el número de reproducciones de la canción: "))
    except:
        print("Error: las descargas deben ser un número entero. La canción no fue registrada.")
        return
    if not validarReproducciones(reproducciones):
        print("Error: las reproducciones deben ser un número entero mayor o igual que 0. "
              "La canción no fue registrada.")
        return

    cancion = {
        "titulo": titulo,
        "duracion": duracion,
        "reproducciones": reproducciones,
        "popular": False
    }
    lista.append(cancion)
    print(f"La canción '{titulo}' fue agregada a la playlist.")


op = 0
coleccionCanciones = []

while op != 6:
    mostrarMenu()
    op = leerOpcion()
    validarOp = False
    

    match op:
        case 1:
            print("Opción 1 - Agregar canción")
            agregarCancion(coleccionCanciones)
          
        case 2:
            print("Opción 2 - Buscar canción")
            buscarTitulo = input("Ingrese el título de la canción que desea buscar: ")
            indice = buscarCancion(coleccionCanciones, buscarTitulo)
            if indice == -1:
                print(f"La canción '{buscarTitulo}' no se encuentra en la playlist.")
            else:
                cancion = coleccionCanciones[indice]
                print(f"Posición: {indice + 1}")
                print(f"Titulo: {cancion['titulo']}")
                print(f"Duración: {cancion['duracion']}")
                print(f"Reproducciones: {cancion['reproducciones']}")
           
        case 3:
            print("Opción 3 - Eliminar canción")
            nombreEliminar = input("Ingrese el nombre de la canción que desea eliminar: ")
            indice = buscarCancion(coleccionCanciones, nombreEliminar)
            if indice == -1:
                print(f"La canción '{nombreEliminar}' no se encuentra en la playlist.")
            else:
                coleccionCanciones.pop(indice)
                print(f"La canción '{nombreEliminar}' ha sido eliminada de la playlist.")
        case 4:
            print("Opción 4 - Actualizar favoritas")
            actualizarFavoritas(coleccionCanciones)
        case 5:
            print("Opción 5 - Mostrar canciones")
            actualizarFavoritas(coleccionCanciones)
            if len(coleccionCanciones) == 0:
                print("La playlist está vacía.")
            else:
                print("=== LISTA DE CANCIONES ===")
                for cancion in coleccionCanciones:
                    print(f"Títullo: {cancion['titulo']}")
                    print(f"Duración (min): {cancion['duracion']}")
                    print(f"Reproducciones: {cancion['reproducciones']}")
                    if cancion["favorita"] == True:
                        estado = "FAVORITA"
                    else:
                        estado = "NO FAVORITA"
                    print(f"Estado: {estado}")
                    print("--------------------------------------------")
        case 6:
            print("Gracias por usar el sistema. Vuelva Pronto")
        case _:
            print("Error: Opción inválida. Ingrese un número del 1 al 6.")