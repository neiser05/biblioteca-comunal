import os

ARCHIVO_LIBROS = "libros.txt"
ARCHIVO_SOCIOS = "socios.txt"
ARCHIVO_MOVIMIENTOS = "movimientos.txt"

codigos = ["L001", "L002", "L003", "L004", "L005"]
titulos = ["Cien años de soledad", "Fundamentos de programacion",
           "El zorro de arriba", "Los rios profundos", "Matematica basica"]
autores = ["Gabriel Garcia Marquez", "Autor desconocido",
           "Jose Maria Arguedas", "Jose Maria Arguedas", "Autor desconocido"]
estados = [1, 1, 0, 1, 1]

socios_codigos = ["S01", "S02"]
socios_nombres = ["Maria Quispe", "Jose Chuquilin"]

PLAZO_DIAS = 7
MULTA_POR_DIA = 0.50
MAX_PRESTAMOS = 3


def limpiar_texto(texto):
    return texto.strip().lower()


def buscar_texto(texto, palabra):
    return limpiar_texto(palabra) in limpiar_texto(texto)


def guardar_libros():
    with open(ARCHIVO_LIBROS, "w", encoding="utf-8") as archivo:
        for i in range(len(codigos)):
            linea = codigos[i] + "|" + titulos[i] + "|" + autores[i] + "|" + str(estados[i])
            archivo.write(linea + "\n")


def cargar_libros():
    if os.path.exists(ARCHIVO_LIBROS):
        with open(ARCHIVO_LIBROS, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split("|")
                if len(datos) == 4:
                    codigo, titulo, autor, estado = datos
                    if codigo in codigos:
                        posicion = codigos.index(codigo)
                        titulos[posicion] = titulo
                        autores[posicion] = autor
                        estados[posicion] = int(estado)
                    else:
                        codigos.append(codigo)
                        titulos.append(titulo)
                        autores.append(autor)
                        estados.append(int(estado))


def guardar_socios():
    with open(ARCHIVO_SOCIOS, "w", encoding="utf-8") as archivo:
        for i in range(len(socios_codigos)):
            archivo.write(socios_codigos[i] + "|" + socios_nombres[i] + "\n")


def cargar_socios():
    if os.path.exists(ARCHIVO_SOCIOS):
        with open(ARCHIVO_SOCIOS, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split("|")
                if len(datos) == 2:
                    codigo, nombre = datos
                    if codigo not in socios_codigos:
                        socios_codigos.append(codigo)
                        socios_nombres.append(nombre)


def registrar_movimiento(mensaje):
    with open(ARCHIVO_MOVIMIENTOS, "a", encoding="utf-8") as archivo:
        archivo.write(mensaje + "\n")


def buscar_libro(codigo):
    for i in range(len(codigos)):
        if limpiar_texto(codigos[i]) == limpiar_texto(codigo):
            return i
    return -1


def buscar_socio(codigo):
    for i in range(len(socios_codigos)):
        if limpiar_texto(socios_codigos[i]) == limpiar_texto(codigo):
            return i
    return -1


def buscar_titulo(palabra):
    encontrado = False
    for i in range(len(titulos)):
        if buscar_texto(titulos[i], palabra):
            print(codigos[i], "-", titulos[i], "-", autores[i])
            encontrado = True
    if not encontrado:
        print("No se encontraron libros.")


def mostrar_libros():
    print("\n--- LIBROS ---")
    for i in range(len(codigos)):
        estado_texto = "Disponible" if estados[i] == 1 else "Prestado"
        print(codigos[i], "|", titulos[i], "|", autores[i], "|", estado_texto)


def registrar_libro(codigo, titulo, autor):
    if buscar_libro(codigo) != -1:
        print("El codigo ya existe.")
        return False
    codigos.append(codigo.strip().upper())
    titulos.append(titulo.strip())
    autores.append(autor.strip())
    estados.append(1)
    guardar_libros()
    print("Libro registrado.")
    return True


def modificar_libro(codigo, nuevo_titulo, nuevo_autor):
    posicion = buscar_libro(codigo)
    if posicion == -1:
        print("Libro no encontrado.")
        return False
    titulos[posicion] = nuevo_titulo.strip()
    autores[posicion] = nuevo_autor.strip()
    guardar_libros()
    print("Libro modificado.")
    return True


def eliminar_libro(codigo):
    posicion = buscar_libro(codigo)
    if posicion == -1:
        print("Libro no encontrado.")
        return False
    if estados[posicion] == 0:
        print("No se puede eliminar un libro prestado.")
        return False
    codigos.pop(posicion)
    titulos.pop(posicion)
    autores.pop(posicion)
    estados.pop(posicion)
    guardar_libros()
    print("Libro eliminado.")
    return True


def registrar_socio(codigo, nombre):
    if buscar_socio(codigo) != -1:
        print("El codigo ya existe.")
        return False
    socios_codigos.append(codigo.strip().upper())
    socios_nombres.append(nombre.strip())
    guardar_socios()
    print("Socio registrado.")
    return True


def mostrar_socios():
    print("\n--- SOCIOS ---")
    for i in range(len(socios_codigos)):
        print(socios_codigos[i], "-", socios_nombres[i])


def contar_prestamos_socio(codigo_socio):
    cantidad = 0
    if os.path.exists(ARCHIVO_MOVIMIENTOS):
        with open(ARCHIVO_MOVIMIENTOS, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split("|")
                if len(datos) >= 3 and datos[1] == codigo_socio:
                    if datos[0] == "PRESTAMO":
                        cantidad += 1
                    elif datos[0] == "DEVOLUCION":
                        cantidad -= 1
    return max(cantidad, 0)


def prestar_libro(codigo_socio, codigo_libro):
    posicion_socio = buscar_socio(codigo_socio)
    posicion_libro = buscar_libro(codigo_libro)

    if posicion_socio == -1:
        print("El socio no existe.")
        return False
    if posicion_libro == -1:
        print("El libro no existe.")
        return False
    if estados[posicion_libro] == 0:
        print("El libro no esta disponible.")
        return False
    if contar_prestamos_socio(codigo_socio) >= MAX_PRESTAMOS:
        print("Limite de prestamos alcanzado.")
        return False

    estados[posicion_libro] = 0
    guardar_libros()
    registrar_movimiento("PRESTAMO|" + codigo_socio + "|" + codigo_libro)
    print("Prestamo registrado. Plazo:", PLAZO_DIAS, "dias.")
    return True


def devolver_libro(codigo_socio, codigo_libro, dias_retraso):
    posicion = buscar_libro(codigo_libro)
    if posicion == -1:
        print("El libro no existe.")
        return False
    if estados[posicion] == 1:
        print("El libro ya esta disponible.")
        return False

    dias_retraso = max(dias_retraso, 0)
    multa = dias_retraso * MULTA_POR_DIA
    estados[posicion] = 1
    guardar_libros()
    registrar_movimiento("DEVOLUCION|" + codigo_socio + "|" + codigo_libro)
    print("Devolucion registrada.")
    print("Multa: S/", format(multa, ".2f"))
    return True


def ordenar_burbuja():
    for i in range(len(titulos) - 1):
        for j in range(len(titulos) - 1 - i):
            if titulos[j].lower() > titulos[j + 1].lower():
                titulos[j], titulos[j + 1] = titulos[j + 1], titulos[j]
                codigos[j], codigos[j + 1] = codigos[j + 1], codigos[j]
                autores[j], autores[j + 1] = autores[j + 1], autores[j]
                estados[j], estados[j + 1] = estados[j + 1], estados[j]
    guardar_libros()
    print("Ordenamiento burbuja realizado.")


def ordenar_seleccion():
    for i in range(len(titulos)):
        menor = i
        for j in range(i + 1, len(titulos)):
            if titulos[j].lower() < titulos[menor].lower():
                menor = j
        titulos[i], titulos[menor] = titulos[menor], titulos[i]
        codigos[i], codigos[menor] = codigos[menor], codigos[i]
        autores[i], autores[menor] = autores[menor], autores[i]
        estados[i], estados[menor] = estados[menor], estados[i]
    guardar_libros()
    print("Ordenamiento por seleccion realizado.")


def menu():
    cargar_libros()
    cargar_socios()

    while True:
        print("\n===== MENU =====")
        print("1. Mostrar libros")
        print("2. Buscar por codigo")
        print("3. Buscar por titulo")
        print("4. Registrar libro")
        print("5. Modificar libro")
        print("6. Eliminar libro")
        print("7. Registrar socio")
        print("8. Mostrar socios")
        print("9. Prestar libro")
        print("10. Devolver libro")
        print("11. Ordenar burbuja")
        print("12. Ordenar seleccion")
        print("13. Historial")
        print("14. Salir")

        opcion = input("Opcion: ").strip()

        if opcion == "1":
            mostrar_libros()
        elif opcion == "2":
            codigo = input("Codigo: ")
            posicion = buscar_libro(codigo)
            if posicion == -1:
                print("Libro no encontrado.")
            else:
                print(codigos[posicion], titulos[posicion], autores[posicion])
        elif opcion == "3":
            buscar_titulo(input("Texto a buscar: "))
        elif opcion == "4":
            registrar_libro(input("Codigo: "), input("Titulo: "), input("Autor: "))
        elif opcion == "5":
            modificar_libro(input("Codigo: "), input("Nuevo titulo: "), input("Nuevo autor: "))
        elif opcion == "6":
            eliminar_libro(input("Codigo: "))
        elif opcion == "7":
            registrar_socio(input("Codigo: "), input("Nombre: "))
        elif opcion == "8":
            mostrar_socios()
        elif opcion == "9":
            socio = input("Codigo de socio: ").strip().upper()
            libro = input("Codigo de libro: ").strip().upper()
            prestar_libro(socio, libro)
        elif opcion == "10":
            socio = input("Codigo de socio: ").strip().upper()
            libro = input("Codigo de libro: ").strip().upper()
            retraso = int(input("Dias de retraso: "))
            devolver_libro(socio, libro, retraso)
        elif opcion == "11":
            ordenar_burbuja()
        elif opcion == "12":
            ordenar_seleccion()
        elif opcion == "13":
            if os.path.exists(ARCHIVO_MOVIMIENTOS):
                with open(ARCHIVO_MOVIMIENTOS, "r", encoding="utf-8") as archivo:
                    print(archivo.read())
            else:
                print("Sin movimientos.")
        elif opcion == "14":
            print("Fin del programa.")
            break
        else:
            print("Opcion incorrecta.")


if __name__ == "__main__":
    menu()
