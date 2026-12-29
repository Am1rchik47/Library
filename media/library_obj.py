from datetime import date

from .exceptions import YearInFutureError, YearNotIntError


class LibraryObj:
    MAX_YEAR = date.today().year
    __last_id = 0

    """Инициализация всех доч. классов"""
    def __init__(self, name, about, janre, year):
        self.name = name
        self.about = about
        self.janre = janre
        self.year = self._check_year(year)
        self.__id = self.__next_id()

    """Следующий id для всех доч. классов"""
    @classmethod
    def __next_id(cls):
        cls.__last_id += 1
        return str(cls.__last_id)

    """Текущий id для всех доч. классов"""
    @property
    def id(self):
        return self.__id

    """Последний id для всех доч. классов"""
    @classmethod
    def last_id(cls):
        return str(cls.__last_id)

    """Проверка года для доч. классов"""
    @classmethod
    def _check_year(cls, year):
        if type(year) is not int:
            raise YearNotIntError("Введенный год не является числом")

        if year > cls.MAX_YEAR:
            raise YearInFutureError("Введенный год не должен быть в будущем")

        return year

    """Превращение в словарь"""
    def to_dict(self):
        return {
            key: value
            for key, value in self.__dict__.items()
            if not key.startswith("_")
        }
