from .library_obj import LibraryObj

# Книга
class Book(LibraryObj):
    """Создание списка книг"""
    __books_list = []

    def __init__(self, name, about, janre, year, pages, author):
        """Инициализация"""
        super().__init__(name, about, janre, year)
        self.pages = pages
        self.author = author
        self.__books_list.append(self)

    @classmethod
    def get_books_list(cls):
        """Получение списка книг"""
        return cls.__books_list

    @classmethod
    def to_dict_books_list(cls):
        """Превращения списка книг в словарь"""
        return {obj.id: obj.to_dict() for obj in cls.__books_list}

    def __str__(self):
        """Перепись print"""
        return (
            f"[id={self.id}] {self.name} — {self.author}, {self.year} г., "
            f"жанр: {self.janre}, {self.pages} стр.\n"
            f"    О книге: {self.about}"
        )
