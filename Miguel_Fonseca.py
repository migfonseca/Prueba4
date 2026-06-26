Carteleras = []

#Funciones para validar contenido
def validar_pelicula(nombre):
    return nombre.strip() != ""

def validar_duracion(duracion):
    try:
        valor_duracion = int(duracion)
        return valor_duracion > 0
    except ValueError:
        return False

def validar_calificacion(calificacion):
    try:
        valor_clasificacion = float(calificacion)
        return 0 <= valor_clasificacion <= 10
    except ValueError:
        return False
    

#Funciones para el menu principal

def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("\n1. Agregar película")
    print("2. Buscar película")
    print("3. Eliminar película")
    print("4. Actualizar disponibilidad")
    print("5. Mostrar películas")
    print("6. Salir")
    print("\n=====================================")

def obtener_opcion():
    while True:
        try:
            leer_opcion = int(input("Ingrese una opcion del menú: "))
            if 1 <= leer_opcion <= 6:
                return leer_opcion
            else:
                print("Ingrese una opcion del menú válida (1-6)")
        except ValueError:
            print("¡Error! Ingrese un numero válido por favor.")

#Funciones para informacion de peliculas

def agregar_pelicula(lista):
    while True:
        nombre = input("Ingrese nombre: ")
        if validar_pelicula(nombre):
            break
        else:
            print("¡Error! El nombre no puede estar vacío ni tener solo espacios.")

while True:
    duracion = input("Ingrese duracion: ")
    if validar_duracion(duracion):
        break
    else:
        print("¡Error! El tiempo debe ser mayor que cero.")

while True:
    calificacion = input("Ingrese calificacion: ")
    if validar_calificacion(calificacion):
        break
    else:
        print("Ingrese un valor entre  0.0 y 10.0")

#Diccionario de pelicula
pelicula = {"Nombre": nombre.strip(),
            "Duración": int(duracion),
            "Calificacion": float(calificacion),
            "Estado": False}

lista.append(pelicula)
print("\n!Pelicula registrada con exito!")

#Funcion de búsqueda
def buscar_pelicula(lista,nombre_buscar):
    for movie in range(len(lista)):
        if lista[movie]["Nombre"].lower() == nombre_buscar.lower():
            return movie
        return -1

#Funcion para actualizar disponibilidad
def actualizar_estado(lista):
    for pelicula in lista:
        if pelicula["Calificacion"] >= 7.0:
            pelicula["Estado"] = True
        else:
            pelicula["Estado"] = False

#Funcion para mostrar peliculas
def mostrar_pelicula(lista):
    actualizar_estado(lista)

    if len(lista) == 0:
        print("No hay peliculas registradas.")
        return

#Mostrar informacion de las peliculas
print("\n=== LISTA DE PELICULAS ===")
for pelicula in lista:
    print(f"Titulo: {pelicula['Nombre']}")
    print(f"Duracion: {duracion}")
    print(f"Calificacion: {calificacion}")

    if pelicula["Estado"]:
        print("Categoria:  DISPONIBLE")
    else:
        print("Categoria:  NO RECOMENDADA")

#MENU PRINCIPAL
leer_opcion = 0

while True:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        agregar_pelicula(Carteleras)
    
    elif opcion == 2:
        buscar_pelicula = input("Ingrese el nombre: ")
        posicion = buscar_pelicula(Carteleras,buscar_pelicula)

        if posicion != -1:
            print("\n======================")
            print(f"Posicion: {posicion}")
            print(f"Nombre: {Carteleras[posicion]['Nombre']}")
            print(f"Calificacion: {Carteleras[posicion][calificacion]}")
            print(f"Duracion: {Carteleras[duracion]} nimuntos")
            if Carteleras[posicion]['Estado']:
                print("Estado: DISPONIBLE")
            else:
                print("Estado: NO RECOMENDADA")
        else:
            print(f"La pelicula {buscar_pelicula} no se encuentra registrada")
    
    elif opcion ==3:
        nombre_eliminar = input("Ingrese el nombre: ")
        posicion = buscar_pelicula(Carteleras,nombre_eliminar)

        if posicion != -1:
            Carteleras.pop(posicion)
            print("Película eliminada con éxito")
        else:
            print(f"La película {nombre_eliminar} no se ecuentra registrada.")
    
    elif opcion == 4:
        actualizar_estado(Carteleras)
        print("Estados actualizados con éxito")
    
    elif opcion == 5:
        mostrar_pelicula(Carteleras)
    
    elif opcion == 6:
        print("\nGracias por usar el sistema. Vuelva Pronto")
            