# for commit

from media import Book, Film, LibraryObj
from media.managers import BookManager, FilmManager

MENU = """
========== БИБЛИОТЕКА ==========
 1. Добавить книгу
 2. Добавить фильм
 3. Удалить книгу
 4. Удалить фильм
 5. Показать все книги
 6. Показать все фильмы
 7. Найти книгу по id
 8. Найти фильм по id
 9. Найти книги по жанру
10. Найти фильмы по жанру
11. Найти книги по автору
12. Найти фильмы по продюсеру
13. Поиск по книгам
14. Поиск по фильмам
 0. Выход
================================
"""


def main():
    actions = {
        "1": BookManager.add_book,
        "2": FilmManager.add_film,
        "3": BookManager.del_book,
        "4": FilmManager.del_film,
        "5": BookManager.get_books,
        "6": FilmManager.get_films,
        "7": BookManager.get_book_by_id,
        "8": FilmManager.get_film_by_id,
        "9": BookManager.get_book_by_janre,
        "10": FilmManager.get_film_by_janre,
        "11": BookManager.get_book_by_author,
        "12": FilmManager.get_film_by_producer,
        "13": BookManager.search_books,
        "14": FilmManager.search_films,
    }

    print("Добро пожаловать в библиотеку!")
    while True:
        print(MENU)
        choice = input("Выберите пункт меню: ").strip()
        if choice == "0":
            print("До свидания!")
            break

        action = actions.get(choice)
        if action is None:
            print("Неверный пункт меню, попробуйте ещё раз")
            continue

        action()
        print()


if __name__ == "__main__":
    main()
