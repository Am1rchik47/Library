from .library_obj import LibraryObj


class Film(LibraryObj):
    # Создание списка фильмов
    __films_list = []

    # Инициализация
    def __init__(self, name, about, janre, year, producer):
        super().__init__(name, about, janre, year)
        self.producer = producer
        self.__films_list.append(self)

    # Получение списка фильмов
    @classmethod
    def get_films_list(cls):
        return cls.__films_list

    # Превращение списка фильмов в словарь
    @classmethod
    def to_dict_films_list(cls):
        return {obj.id: obj.to_dict() for obj in cls.__films_list}

    # Перепись print
    def __str__(self):
        return (
            f"[id={self.id}] {self.name} — {self.producer}, {self.year} г., "
            f"жанр: {self.janre}\n"
            f"    О фильме: {self.about}"
        )
