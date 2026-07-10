class Usuario:
    """
    Representa un usuario registrado en la biblioteca.

    Principio SRP:
    Esta clase solamente administra la información propia de un usuario.
    No registra materiales ni controla el menú del programa.
    """

    def __init__(
        self,
        identificacion: str,
        nombre: str,
        correo: str,
    ) -> None:
        self._identificacion = identificacion
        self._nombre = nombre
        self._correo = correo

    @property
    def identificacion(self) -> str:
        """Devuelve la identificación del usuario."""
        return self._identificacion

    @property
    def nombre(self) -> str:
        """Devuelve el nombre del usuario."""
        return self._nombre

    @property
    def correo(self) -> str:
        """Devuelve el correo electrónico del usuario."""
        return self._correo

    def mostrar_informacion(self) -> str:
        """Devuelve la información del usuario."""

        return (
            f"Identificación: {self.identificacion} | "
            f"Nombre: {self.nombre} | "
            f"Correo: {self.correo}"
        )