from modelos.material import MaterialBibliografico
from modelos.usuario import Usuario


class Biblioteca:
    """
    Servicio encargado de administrar materiales y usuarios.

    Principio SRP:
    Su responsabilidad es gestionar las colecciones de la biblioteca.

    Esta clase no solicita datos mediante input() y tampoco muestra
    el menú de la aplicación. Esa responsabilidad pertenece a main.py.
    """

    def __init__(self) -> None:
        self._materiales: list[MaterialBibliografico] = []
        self._usuarios: list[Usuario] = []

    def registrar_material(
        self,
        material: MaterialBibliografico,
    ) -> str:
        """
        Registra un material si su código no existe.

        La anotación MaterialBibliografico permite recibir objetos
        Libro, Revista o cualquier futura clase hija válida.
        """

        if self._buscar_material_por_codigo(material.codigo) is not None:
            return (
                f"Ya existe un material con el código "
                f"{material.codigo}."
            )

        self._materiales.append(material)

        return f'El material "{material.titulo}" fue registrado.'

    def registrar_usuario(self, usuario: Usuario) -> str:
        """Registra un usuario si su identificación no existe."""

        if (
            self._buscar_usuario_por_identificacion(
                usuario.identificacion
            )
            is not None
        ):
            return (
                "Ya existe un usuario con la identificación "
                f"{usuario.identificacion}."
            )

        self._usuarios.append(usuario)

        return f'El usuario "{usuario.nombre}" fue registrado.'

    def listar_materiales(self) -> list[str]:
        """
        Devuelve la información de todos los materiales.

        Polimorfismo:
        Cada objeto responde al mismo método mostrar_informacion(),
        pero Libro y Revista generan información diferente.

        Principio LSP:
        El servicio trabaja con MaterialBibliografico y puede recibir
        cualquiera de sus clases hijas sin alterar su funcionamiento.
        """

        return [
            material.mostrar_informacion()
            for material in self._materiales
        ]

    def listar_usuarios(self) -> list[str]:
        """Devuelve la información de todos los usuarios."""

        return [
            usuario.mostrar_informacion()
            for usuario in self._usuarios
        ]

    def _buscar_material_por_codigo(
        self,
        codigo: str,
    ) -> MaterialBibliografico | None:
        """
        Busca internamente un material mediante su código.

        El guion bajo inicial indica que este método está pensado
        para uso interno dentro de la clase Biblioteca.
        """

        for material in self._materiales:
            if material.codigo == codigo:
                return material

        return None

    def _buscar_usuario_por_identificacion(
        self,
        identificacion: str,
    ) -> Usuario | None:
        """Busca internamente un usuario por su identificación."""

        for usuario in self._usuarios:
            if usuario.identificacion == identificacion:
                return usuario

        return None