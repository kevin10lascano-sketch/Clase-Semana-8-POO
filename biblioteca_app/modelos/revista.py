from modelos.material import MaterialBibliografico


class Revista(MaterialBibliografico):
    """
    Representa una revista registrada en la biblioteca.

    Principio OCP:
    El sistema se amplía agregando esta nueva clase sin modificar
    el funcionamiento de Libro ni la lógica de listado.
    """

    def __init__(
        self,
        codigo: str,
        titulo: str,
        numero_edicion: int,
        mes_publicacion: str,
    ) -> None:
        super().__init__(codigo, titulo)

        self._numero_edicion = numero_edicion
        self._mes_publicacion = mes_publicacion

    @property
    def numero_edicion(self) -> int:
        """Devuelve el número de edición de la revista."""
        return self._numero_edicion

    @property
    def mes_publicacion(self) -> str:
        """Devuelve el mes de publicación de la revista."""
        return self._mes_publicacion

    def mostrar_informacion(self) -> str:
        """
        Devuelve la información específica de una revista.

        Aunque Libro y Revista implementan el mismo método,
        cada clase genera un resultado diferente.
        """

        return (
            f"[Revista] Código: {self.codigo} | "
            f"Título: {self.titulo} | "
            f"Edición: {self.numero_edicion} | "
            f"Publicación: {self.mes_publicacion}"
        )