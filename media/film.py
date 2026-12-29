from .library_obj import LibraryObj


class Film(LibraryObj):
    """Фильм- обьект класса LibraryObj"""

    __films_list = []  # Создание списка фильмов
    
    def __init__(self, name, about, janre, year, producer):
        """Инициализация"""
        super().__init__(name, about, janre, year)
        self.producer = producer
        self.__films_list.append(self)

    @classmethod
    def get_films_list(cls):
        """Получение списка фильмов"""
        return cls.__films_list

   
    @classmethod
    def to_dict_films_list(cls):
        """Превращение списка фильмов в словарь"""
        return {obj.id: obj.to_dict() for obj in cls.__films_list}

    def __str__(self):
        """Перепись print"""
        return (
            f"[id={self.id}] {self.name} — {self.producer}, {self.year} г., "
            f"жанр: {self.janre}\n"
            f"    О фильме: {self.about}"
        )
