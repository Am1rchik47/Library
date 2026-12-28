from media.book import Book
from media.exceptions import BookNotExistsError, WrongIdFormatError, YearInFutureError
from media.managers.manager import Manager


class BookManager(Manager):
    """Управление книгами библиотеки."""

    model = Book
    list_method = "get_books_list"
    not_exists_error = BookNotExistsError
    search_fields = ("name", "about", "janre", "author")

    @classmethod
    def add_book(cls):
        name = input("Название книги: ").strip()
        about = input("О книге: ").strip()
        janre = input("Жанр книги: ").strip()
        year_raw = input("Год выпуска книги: ").strip()
        pages_raw = input("Сколько страниц в книге: ").strip()
        author = input("Автор книги: ").strip()

        try:
            year = int(year_raw)
        except ValueError:
            print("Введенный год не является числом")
            return None

        try:
            pages = int(pages_raw)
        except ValueError:
            print("Количество страниц должно быть числом")
            return None

        try:
            book = cls.model(name, about, janre, year, pages, author)
        except YearInFutureError as error:
            print(error)
            return None

        print(f"Книга «{book.name}» добавлена. Id: {book.id}")
        return book

    @classmethod
    def del_book(cls):
        id_for_delete = input("Введите id для удаления книги: ").strip()
        try:
            book = cls.get_by_id(id_for_delete)
        except (BookNotExistsError, WrongIdFormatError) as error:
            print(error)
            return

        print(f"Книга для удаления: {book.name} (id={book.id})")
        confirm = input("Точно? (y/n): ").strip().lower()
        if confirm in ("y", "yes", "д", "да"):
            cls.delete_by_id(id_for_delete)
            print("Книга удалена")
        else:
            print("Удаление отменено")

    @classmethod
    def get_book_by_id(cls):
        id_for_get = input("Id для получения книги: ").strip()
        try:
            book = cls.get_by_id(id_for_get)
        except (BookNotExistsError, WrongIdFormatError) as error:
            print(error)
            return
        print(book)

    @classmethod
    def get_book_by_janre(cls):
        janre_to_get = input("Жанр для получения книги: ").strip()
        books = cls.find_by_field("janre", janre_to_get)
        cls.print_objects(books, f"Книг в жанре «{janre_to_get}» не найдено")

    @classmethod
    def get_book_by_author(cls):
        author_to_get = input("Автор для получения книги: ").strip()
        books = cls.find_by_field("author", author_to_get)
        cls.print_objects(books, f"Книг автора «{author_to_get}» не найдено")

    @classmethod
    def get_books(cls):
        cls.print_objects(cls._get_all(), "Список книг пуст")

    @classmethod
    def search_books(cls):
        query = input("Что мы ищем?: ").strip()
        cls.print_objects(cls.search(query), "Ничего не найдено")
