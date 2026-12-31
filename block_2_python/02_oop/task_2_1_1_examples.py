import datetime

class Car:
    """Автомобиль.

    Attributes:
        make (str): Марка.
        model (str): Модель.
        year (str): Год выпуска.
    """
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

my_car = Car("hendai", "solaris", "2012")
print(f'марка машины {my_car.make},'
      f'\nмодель {my_car.model},'
      f'\nгод выпуска - {my_car.year}')

# пример 2
print("\n=== Пример 2: WashingMachine ===")

class WashingMachine:
    """Стиральная машина.

    Attributes:
        brand (str): Марка.
        model (str): Модель.
        purchase_date (datetime.date): Дата покупки.
        warranty_length (int): Срок гарантии в днях.
    """
    def __init__(self, brand, model, purchase_date, warranty_length):
        self.brand = brand
        self.model = model
        self.purchase_date = purchase_date
        self.warranty_length = warranty_length

    def remaining_warranty_time(self):
        """Вычисляет оставшийся срок гарантии.

        Returns:
            str: Сообщение о том, сколько дней осталось, или что гарантия истекла.
        """
        today = datetime.date.today()
        warranty_end_date = self.purchase_date + datetime.timedelta(days=self.warranty_length)
        remaining_time = warranty_end_date - today
        if remaining_time.days < 0:
            return "Срок гарантии истек."
        else:
            return "Срок гарантии истекает через {} дней".format(remaining_time.days)

my_washing_mashine = WashingMachine("LG", "A23", datetime.date(2022, 5, 7), 1550)
print(my_washing_mashine.remaining_warranty_time())

# пример 3
print("\n=== Пример 3: Vehicle ===")

class Vehicle:
    """Транспортное средство.

    Attributes:
        make (str): Марка.
        model (str): Модель.
        year (int): Год выпуска.
        price (int): Стоимость.
    """
    def __init__(self, make, model, year, price):
        self.make = make
        self.model = model
        self.year = year
        self.price = price

    def display_info(self):
        """Выводит информацию о транспортном средстве."""
        print(f"{self.make} {self.model} ({self.year}) — ${self.price}")


# наследование: Car наследует Vehicle
class Car(Vehicle):
    """Легковой автомобиль (наследует Vehicle)."""
    def __init__(self, make, model, year, price, doors, body_style):
        # super(): вызов родительского __init__
        super().__init__(make, model, year, price)
        self.doors = doors
        self.body_style = body_style

    # переопределение метода (полиморфизм)
    def display_info(self):
        """Переопределённый display_info: добавляет двери и стиль кузова."""
        super().display_info()
        print(f"  doors: {self.doors}, body: {self.body_style}")


# наследование: Truck наследует Vehicle
class Truck(Vehicle):
    """Грузовик (наследует Vehicle)."""
    def __init__(self, make, model, year, price, bed_length, towing_capacity):
        # super(): вызов родительского __init__
        super().__init__(make, model, year, price)
        self.bed_length = bed_length
        self.towing_capacity = towing_capacity

    # переопределение метода (полиморфизм)
    def display_info(self):
        """Переопределённый display_info: добавляет длину кузова и тягу."""
        super().display_info()
        print(f"  bed: {self.bed_length}, towing: {self.towing_capacity}")


car = Car("Honda", "Civic", 2021, 25000, 4, "sedan")
truck = Truck("Ford", "F-150", 2020, 40000, 6.5, 5000)
car.display_info()
truck.display_info()

# пример 4
print("\n=== Пример 4: book ===")

# инкапсуляция: статус is_available меняется только через методы
class Book:
    """Книга.

    Attributes:
        title (str): Название.
        author (str): Автор.
        isbn (str): ISBN.
        is_available (bool): Доступна ли книга.
    """
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_available = True

    # инкапсуляция: метод проверяет и меняет статус
    def check_out(self):
        """Выдаёт книгу, если она доступна.

        Если книга уже выдана — печатает сообщение.
        """
        if self.is_available:
            self.is_available = False
            print(f"Book '{self.title}' checked out.")
        else:
            print(f"Book '{self.title}' is not available.")

    def check_in(self):
        """Возвращает книгу (делает её доступной)."""
        self.is_available = True
        print(f"Book '{self.title}' checked in.")


book = Book("1984", "George Orwell", "123-456")
book.check_out()
book.check_out()
book.check_in()