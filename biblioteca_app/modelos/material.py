from abc import ABC, abstractmethod


class MaterialBibliografico(ABC):
    """
    Clase base para los materiales administrados por la biblioteca.

    Esta clase reúne los atributos comunes de libros y revistas.

    Principio OCP:
    El sistema puede incorporar nuevos materiales mediante nuevas
    clases hijas, sin modificar la estructura de esta clase base.
    """

    def __init__(self, codigo: str, titulo: str) -> None:
        self._codigo = codigo
        self._titulo = titulo

    @property
    def codigo(self) -> str:
        """Devuelve el código único del material."""
        return self._codigo

    @property
    def titulo(self) -> str:
        """Devuelve el título del material."""
        return self._titulo

    @abstractmethod
    def mostrar_informacion(self) -> str:
        """
        Define el comportamiento que todas las clases hijas deben cumplir.

        Principio LSP:
        Cualquier clase hija debe poder utilizarse como un material
        bibliográfico y proporcionar su información correctamente.
        """
        raise NotImplementedError