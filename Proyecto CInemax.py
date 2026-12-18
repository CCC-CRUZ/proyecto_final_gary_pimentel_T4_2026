# ==========================================
# SISTEMA DE RESERVAS DEL CINE CINEMAX
# ==========================================

# Cartelera de peliculas de toda la semana

cartelera = {
    "Lunes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 1, "horario": "2:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 2, "horario": "4:30 pm", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 3, "horario": "6:00 pm", "formato": "4DX"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 4, "horario": "5:30 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 5, "horario": "8:00 pm", "formato": "CXC"}
    ],

    "Martes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 3, "horario": "5:00 pm", "formato": "4DX"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 1, "horario": "7:00 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 2, "horario": "3:00 pm", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 5, "horario": "6:30 pm", "formato": "3D"},
        {"pelicula": "El Final", "sala": 4, "horario": "9:00 pm", "formato": "Normal"}
    ],

    "Miércoles": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 4, "horario": "4:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 5, "horario": "2:30 pm", "formato": "CXC"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 1, "horario": "7:30 pm", "formato": "3D"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 2, "horario": "5:00 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "8:30 pm", "formato": "4DX"}
    ],

    "Jueves": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 2, "horario": "6:30 pm", "formato": "3D"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 3, "horario": "3:30 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 4, "horario": "8:00 pm", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 1, "horario": "2:00 pm", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 5, "horario": "5:30 pm", "formato": "CXC"}
    ],

    "Viernes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 5, "horario": "4:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 4, "horario": "7:00 pm", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 1, "horario": "5:30 pm", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 3, "horario": "9:00 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 2, "horario": "2:30 pm", "formato": "4DX"}
    ],

    "Sábado": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 1, "horario": "3:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 2, "horario": "6:00 pm", "formato": "4DX"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 5, "horario": "8:30 pm", "formato": "3D"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 4, "horario": "4:30 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "7:30 pm", "formato": "CXC"}
    ],

    "Domingo": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 3, "horario": "2:30 pm", "formato": "3D"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 5, "horario": "5:00 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 2, "horario": "7:00 pm", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 1, "horario": "8:30 pm", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 4, "horario": "4:00 pm", "formato": "Normal"}
    ]
}


# ==========================================
# CREAR LOS ASIENTOS DE LAS FUNCIONES
# ==========================================

asientos = {}

for dia in cartelera:

    asientos[dia] = {}

    for funcion in cartelera[dia]:

        sala = funcion["sala"]
        horario = funcion["horario"]

        matriz = []

        for fila in range(5):
            fila_asientos = []

            for columna in range(6):
                fila_asientos.append(".")

            matriz.append(fila_asientos)

        asientos[dia][(sala, horario)] = matriz


# Diccionario para guardar los nombres de las personas
reservas = {}


# ==========================================
# FUNCION PARA BUSCAR UNA FUNCION
# ==========================================

def buscar_funcion(dia, sala, horario):

    if dia not in cartelera:
        return None

    for funcion in cartelera[dia]:

        if funcion["sala"] == sala and funcion["horario"] == horario:
            return funcion

    return None


# ==========================================
# FUNCION PARA MOSTRAR LA CARTELERA
# ==========================================

def mostrar_cartelera():

    dia = input("Ingrese el dia: ").capitalize()

    if dia in cartelera:

        print("\n===== CARTELERA DE", dia.upper(), "=====")

        for funcion in cartelera[dia]:

            print("--------------------------------")
            print("Pelicula:", funcion["pelicula"])
            print("Sala:", funcion["sala"])
            print("Horario:", funcion["horario"])
            print("Formato:", funcion["formato"])

    else:
        print("El dia ingresado no existe.")


# ==========================================
# FUNCION PARA MOSTRAR LOS ASIENTOS
# ==========================================

def mostrar_asientos():

    dia = input("Ingrese el dia: ").capitalize()

    if dia not in cartelera:
        print("Dia incorrecto.")
        return

    sala = int(input("Ingrese el numero de sala: "))
    horario = input("Ingrese el horario: ")

    funcion = buscar_funcion(dia, sala, horario)

    if funcion == None:
        print("No existe una funcion con esos datos.")
        return

    matriz = asientos[dia][(sala, horario)]

    print("\nPelicula:", funcion["pelicula"])
    print("Formato:", funcion["formato"])
    print("Sala:", sala)

    print("\n     1  2  3  4  5  6")

    letras = ["A", "B", "C", "D", "E"]

    for i in range(5):

        print(letras[i], end="    ")

        for j in range(6):
            print(matriz[i][j], end="  ")

        print()


# ==========================================
# FUNCION PARA RESERVAR UN ASIENTO
# ==========================================

def reservar_asiento():

    dia = input("Ingrese el dia: ").capitalize()

    if dia not in cartelera:
        print("Dia incorrecto.")
        return

    sala = int(input("Ingrese la sala: "))
    horario = input("Ingrese el horario: ")

    funcion = buscar_funcion(dia, sala, horario)

    if funcion == None:
        print("No se encontro esa funcion.")
        return

    mostrar_asientos_funcion(dia, sala, horario)

    asiento = input("Ingrese el asiento (ejemplo C3): ").upper()

    if len(asiento) != 2:
        print("Asiento incorrecto.")
        return

    fila = asiento[0]
    columna = asiento[1]

    letras = ["A", "B", "C", "D", "E"]

    if fila not in letras or columna not in "123456":
        print("El asiento no existe.")
        return

    numero_fila = letras.index(fila)
    numero_columna = int(columna) - 1

    matriz = asientos[dia][(sala, horario)]

    if matriz[numero_fila][numero_columna] == "X":
        print("Ese asiento ya esta ocupado.")
        return

    nombre = input("Ingrese su nombre: ")

    matriz[numero_fila][numero_columna] = "X"

    clave = (dia, sala, horario, asiento)

    reservas[clave] = nombre

    print("\n¡RESERVA REALIZADA CON EXITO!")
    print("Nombre:", nombre)
    print("Pelicula:", funcion["pelicula"])
    print("Sala:", sala)
    print("Horario:", horario)
    print("Formato:", funcion["formato"])
    print("Asiento:", asiento)


# ==========================================
# FUNCION AUXILIAR PARA MOSTRAR ASIENTOS
# ==========================================

def mostrar_asientos_funcion(dia, sala, horario):

    matriz = asientos[dia][(sala, horario)]

    print("\n     1  2  3  4  5  6")

    letras = ["A", "B", "C", "D", "E"]

    for i in range(5):

        print(letras[i], end="    ")

        for j in range(6):
            print(matriz[i][j], end="  ")

        print()


# ==========================================
# FUNCION PARA CANCELAR UNA RESERVA
# ==========================================

def cancelar_reserva():

    dia = input("Ingrese el dia: ").capitalize()

    if dia not in cartelera:
        print("Dia incorrecto.")
        return

    sala = int(input("Ingrese la sala: "))
    horario = input("Ingrese el horario: ")

    funcion = buscar_funcion(dia, sala, horario)

    if funcion == None:
        print("No se encontro esa funcion.")
        return

    asiento = input("Ingrese el asiento que desea cancelar: ").upper()

    if len(asiento) != 2:
        print("Asiento incorrecto.")
        return

    letras = ["A", "B", "C", "D", "E"]

    fila = asiento[0]
    columna = asiento[1]

    if fila not in letras or columna not in "123456":
        print("El asiento no existe.")
        return

    numero_fila = letras.index(fila)
    numero_columna = int(columna) - 1

    matriz = asientos[dia][(sala, horario)]

    if matriz[numero_fila][numero_columna] == ".":

        print("Este asiento no tiene ninguna reserva.")
        return

    matriz[numero_fila][numero_columna] = "."

    clave = (dia, sala, horario, asiento)

    if clave in reservas:
        nombre = reservas[clave]
        del reservas[clave]

        print("Reserva cancelada correctamente.")
        print("Reserva de:", nombre)

    else:
        print("Reserva cancelada correctamente.")


# ==========================================
# FUNCION PARA VER DISPONIBILIDAD
# ==========================================

def ver_disponibilidad():

    dia = input("Ingrese el dia: ").capitalize()

    if dia not in cartelera:
        print("Dia incorrecto.")
        return

    print("\n===== DISPONIBILIDAD DE", dia.upper(), "=====")

    for funcion in cartelera[dia]:

        sala = funcion["sala"]
        horario = funcion["horario"]

        matriz = asientos[dia][(sala, horario)]

        ocupados = 0

        for fila in matriz:

            for asiento in fila:

                if asiento == "X":
                    ocupados = ocupados + 1

        libres = 30 - ocupados

        print("--------------------------------")
        print("Pelicula:", funcion["pelicula"])
        print("Sala:", sala)
        print("Horario:", horario)
        print("Asientos libres:", libres)
        print("Asientos ocupados:", ocupados)


# ==========================================
# MENU PRINCIPAL
# ==========================================

opcion = 0

while opcion != 6:

    print("\n================================")
    print("   CINEMAX - SISTEMA DE RESERVAS")
    print("================================")
    print("1. Ver cartelera de un dia")
    print("2. Mostrar asientos de una funcion")
    print("3. Reservar asiento")
    print("4. Cancelar reserva")
    print("5. Ver disponibilidad")
    print("6. Salir")

    opcion = int(input("\nSeleccione una opcion: "))

    if opcion == 1:

        mostrar_cartelera()

    elif opcion == 2:

        mostrar_asientos()

    elif opcion == 3:

        reservar_asiento()

    elif opcion == 4:

        cancelar_reserva()

    elif opcion == 5:

        ver_disponibilidad()

    elif opcion == 6:

        print("\nGracias por utilizar CineMax.")

    else:

        print("Opcion incorrecta. Intente nuevamente.")
