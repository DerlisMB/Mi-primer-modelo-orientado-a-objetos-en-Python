class Manga:
    """Clase que representa un manga"""

    def __init__(self, titulo: str, autor: str, capitulos: int):
        self.titulo = titulo
        self.autor = autor
        self.capitulos = capitulos
        self.leido = False

    def mostrar_info(self) -> None:
        estado = "Leído" if self.leido else "Pendiente"
        print(f"'{self.titulo}' de {self.autor} ({self.capitulos} capítulos) - Estado: {estado}")

    def marcar_como_leido(self) -> None:
        self.leido = True
        print(f"Se marcó '{self.titulo}' como leído.")


if __name__ == "__main__":
    manga1 = Manga("Tokyo Ghoul", "Sui Ishida", 143)
    manga2 = Manga("Tokyo Ghoul:re", "Sui Ishida", 179)

    manga1.mostrar_info()
    manga1.marcar_como_leido()
    manga1.mostrar_info()

    print()
    manga2.mostrar_info()