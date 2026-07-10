from modelos.libro import Libro
from modelos.revista import Revista
from modelos.usuario import Usuario
from servicios.biblioteca import Biblioteca


def mostrar_menu() -> None:
    """
    Presenta las opciones disponibles.

    Esta función solamente muestra el menú.
    No registra ni modifica directamente las colecciones.
    """

    print("\n=== SISTEMA DE BIBLIOTECA ===")
    print("1. Registrar libro")
    print("2. Registrar revista")
    print("3. Registrar usuario")
    print("4. Listar materiales")
    print("5. Listar usuarios")
    print("0. Salir")


def registrar_libro(biblioteca: Biblioteca) -> None:
    """Solicita los datos y crea un objeto Libro."""

    print("\n--- REGISTRO DE LIBRO ---")

    codigo = input("Código: ").strip()
    titulo = input("Título: ").strip()
    autor = input("Autor: ").strip()

    try:
        numero_paginas = int(
            input("Número de páginas: ")
        )
    except ValueError:
        print("El número de páginas debe ser un valor entero.")
        return

    if numero_paginas <= 0:
        print("El número de páginas debe ser mayor que cero.")
        return

    libro = Libro(
        codigo=codigo,
        titulo=titulo,
        autor=autor,
        numero_paginas=numero_paginas,
    )

    resultado = biblioteca.registrar_material(libro)
    print(resultado)


def registrar_revista(biblioteca: Biblioteca) -> None:
    """Solicita los datos y crea un objeto Revista."""

    print("\n--- REGISTRO DE REVISTA ---")

    codigo = input("Código: ").strip()
    titulo = input("Título: ").strip()

    try:
        numero_edicion = int(
            input("Número de edición: ")
        )
    except ValueError:
        print("El número de edición debe ser un valor entero.")
        return

    if numero_edicion <= 0:
        print("El número de edición debe ser mayor que cero.")
        return

    mes_publicacion = input(
        "Mes de publicación: "
    ).strip()

    revista = Revista(
        codigo=codigo,
        titulo=titulo,
        numero_edicion=numero_edicion,
        mes_publicacion=mes_publicacion,
    )

    resultado = biblioteca.registrar_material(revista)
    print(resultado)


def registrar_usuario(biblioteca: Biblioteca) -> None:
    """Solicita los datos y crea un objeto Usuario."""

    print("\n--- REGISTRO DE USUARIO ---")

    identificacion = input("Identificación: ").strip()
    nombre = input("Nombre: ").strip()
    correo = input("Correo: ").strip()

    usuario = Usuario(
        identificacion=identificacion,
        nombre=nombre,
        correo=correo,
    )

    resultado = biblioteca.registrar_usuario(usuario)
    print(resultado)


def mostrar_materiales(biblioteca: Biblioteca) -> None:
    """
    Solicita al servicio la información de los materiales
    y presenta los resultados en consola.
    """

    materiales = biblioteca.listar_materiales()

    if not materiales:
        print("\nNo existen materiales registrados.")
        return

    print("\n=== MATERIALES REGISTRADOS ===")

    for informacion in materiales:
        print(informacion)


def mostrar_usuarios(biblioteca: Biblioteca) -> None:
    """Presenta los usuarios registrados."""

    usuarios = biblioteca.listar_usuarios()

    if not usuarios:
        print("\nNo existen usuarios registrados.")
        return

    print("\n=== USUARIOS REGISTRADOS ===")

    for informacion in usuarios:
        print(informacion)


def main() -> None:
    """
    Punto de arranque de la aplicación.

    main.py crea el servicio Biblioteca y coordina la interacción
    entre el usuario y las diferentes operaciones del sistema.
    """

    biblioteca = Biblioteca()

    while True:
        mostrar_menu()

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_libro(biblioteca)

        elif opcion == "2":
            registrar_revista(biblioteca)

        elif opcion == "3":
            registrar_usuario(biblioteca)

        elif opcion == "4":
            mostrar_materiales(biblioteca)

        elif opcion == "5":
            mostrar_usuarios(biblioteca)

        elif opcion == "0":
            print("\nPrograma finalizado.")
            break

        else:
            print("\nSeleccione una opción válida.")


if __name__ == "__main__":
    main()