from modelos.material import MaterialBibliografico


class Libro(MaterialBibliografico):
    """
    Representa un libro registrado en la biblioteca.

    Principio SRP:
    Esta clase tiene una responsabilidad concreta:
    representar los datos y el comportamiento de un libro.
    """

    def __init__(
        self,
        codigo: str,
        titulo: str,
        autor: str,
        numero_paginas: int,
    ) -> None:
        super().__init__(codigo, titulo)

        self._autor = autor
        self._numero_paginas = numero_paginas

    @property
    def autor(self) -> str:
        """Devuelve el autor del libro."""
        return self._autor

    @property
    def numero_paginas(self) -> int:
        """Devuelve el número de páginas del libro."""
        return self._numero_paginas

    def mostrar_informacion(self) -> str:
        """
        Devuelve la información específica de un libro.

        Este método sobrescribe el comportamiento definido
        en MaterialBibliografico.
        """

        return (
            f"[Libro] Código: {self.codigo} | "
            f"Título: {self.titulo} | "
            f"Autor: {self.autor} | "
            f"Páginas: {self.numero_paginas}"
        )