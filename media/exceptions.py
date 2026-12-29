class WrongIdFormatError(ValueError):
    """Неверный формат id"""
    pass


class YearNotIntError(TypeError):
    """Год не является числом"""
    pass


class YearInFutureError(ValueError):
    """Год в будущем"""
    pass


class BookNotExistsError(ValueError):
    """Книги не существует"""
    pass


class FilmNotExistsError(ValueError):
    """Фильма не существует"""
    pass
