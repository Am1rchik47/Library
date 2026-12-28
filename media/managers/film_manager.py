from media.exceptions import FilmNotExistsError, WrongIdFormatError, YearInFutureError
from media.film import Film
from media.managers.manager import Manager


class FilmManager(Manager):
    """Управление фильмами библиотеки."""

    model = Film
    list_method = "get_films_list"
    not_exists_error = FilmNotExistsError
    search_fields = ("name", "about", "janre", "producer")

    @classmethod
    def add_film(cls):
        name = input("Название фильма: ").strip()
        about = input("О фильме: ").strip()
        janre = input("Жанр фильма: ").strip()
        year_raw = input("Год выпуска фильма: ").strip()
        producer = input("Продюсер фильма: ").strip()

        try:
            year = int(year_raw)
        except ValueError:
            print("Введенный год не является числом")
            return None

        try:
            film = cls.model(name, about, janre, year, producer)
        except YearInFutureError as error:
            print(error)
            return None

        print(f"Фильм «{film.name}» добавлен. Id: {film.id}")
        return film

    @classmethod
    def del_film(cls):
        id_for_delete = input("Введите id для удаления фильма: ").strip()
        try:
            film = cls.get_by_id(id_for_delete)
        except (FilmNotExistsError, WrongIdFormatError) as error:
            print(error)
            return

        print(f"Фильм для удаления: {film.name} (id={film.id})")
        confirm = input("Точно? (y/n): ").strip().lower()
        if confirm in ("y", "yes", "д", "да"):
            cls.delete_by_id(id_for_delete)
            print("Фильм удалён")
        else:
            print("Удаление отменено")

    @classmethod
    def get_film_by_id(cls):
        id_for_get = input("Id для получения фильма: ").strip()
        try:
            film = cls.get_by_id(id_for_get)
        except (FilmNotExistsError, WrongIdFormatError) as error:
            print(error)
            return
        print(film)

    @classmethod
    def get_film_by_janre(cls):
        janre_to_get = input("Жанр для получения фильма: ").strip()
        films = cls.find_by_field("janre", janre_to_get)
        cls.print_objects(films, f"Фильмов в жанре «{janre_to_get}» не найдено")

    @classmethod
    def get_film_by_producer(cls):
        producer_to_get = input("Продюсер для получения фильма: ").strip()
        films = cls.find_by_field("producer", producer_to_get)
        cls.print_objects(films, f"Фильмов продюсера «{producer_to_get}» не найдено")

    @classmethod
    def get_films(cls):
        cls.print_objects(cls.get_all(), "Список фильмов пуст")

    @classmethod
    def search_films(cls):
        query = input("Что мы ищем?: ").strip()
        cls.print_objects(cls.search(query), "Ничего не найдено")
