from media.exceptions import WrongIdFormatError


class Manager:
    """Базовый менеджер для коллекции объектов библиотеки.

    Наследники задают:
        model — класс объектов (Book или Film);
        list_method — имя метода модели, возвращающего список объектов;
        not_exists_error — исключение, если объект с таким id не найден;
        search_fields — поля, по которым идёт поиск.
    """

    model = None
    list_method = None
    not_exists_error = ValueError
    search_fields = ()

    @classmethod
    def _get_all(cls):
        """Список всех объектов."""
        return getattr(cls.model, cls.list_method)()

    @staticmethod
    def _normalize_id(raw_id):
        """Проверяет формат id и возвращает его в нормализованном виде."""
        id_str = str(raw_id).strip()
        if not id_str.isdigit() or int(id_str) <= 0:
            raise WrongIdFormatError("Id должен быть положительным целым числом")
        return str(int(id_str))

    @classmethod
    def get_by_id(cls, raw_id):
        id_str = cls._normalize_id(raw_id)
        for obj in cls.get_all():
            if obj.id == id_str:
                return obj
        raise cls.not_exists_error(f"Объект с id={id_str} не найден")

    @classmethod
    def delete_by_id(cls, raw_id):
        obj = cls.get_by_id(raw_id)
        cls.get_all().remove(obj)
        return obj

    @classmethod
    def find_by_field(cls, field, value):
        """Все объекты, у которых значение поля содержит подстроку value."""
        value = str(value).strip().lower()
        return [
            obj
            for obj in cls.get_all()
            if value in str(getattr(obj, field, "")).lower()
        ]

    @classmethod
    def search(cls, query):
        query = str(query).strip().lower()
        if not query:
            return []

        results = []
        for obj in cls.get_all():
            for field in cls.search_fields:
                value = str(getattr(obj, field, "")).lower()
                if query in value:
                    results.append(obj)
                    break  # Нашли совпадение - уходим

        return results

    @staticmethod
    def print_objects(objects, empty_message="Ничего не найдено"):
        if not objects:
            print(empty_message)
            return
        for obj in objects:
            print(obj)
            print("-" * 50)
