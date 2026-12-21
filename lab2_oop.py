import csv
import random
import xml.etree.ElementTree as ET

# ============================================================
# PART 1: Book class / ЧАСТЬ 1: Класс Book
# ============================================================

class Book:
    # Initializer / Инициализатор
    def __init__(self, title: str, author: str, year: str, publisher: str = "", downloads: int = 0):
        self.title = title          # Book title / Название книги
        self.author = author        # Author / Автор
        self.year = year            # Year / Год
        self.publisher = publisher  # Publisher / Издательство
        self.downloads = downloads  # Downloads / Скачивания

    # Check title length > 30 / Проверка длины названия > 30
    def is_long_title(self) -> bool:
        return len(self.title) > 30

    # Check Variant 2 years: 1991 and 1996 / Проверка годов Варианта 2: 1991 и 1996
    def is_target_year(self) -> bool:
        return self.year in ["1991", "1996"]

    # Bibliographic reference format / Формат библиографической ссылки
    def reference(self) -> str:
        return f"{self.author}. {self.title} - {self.year}"


# ============================================================
# PART 2: BookCatalog class (CSV tasks) / ЧАСТЬ 2: Класс BookCatalog (CSV)
# ============================================================

class BookCatalog:
    # Initializer / Инициализатор
    def __init__(self, filename: str):
        self.filename = filename
        self.books = []
        self._load_books()

    # Load CSV file / Загрузка CSV файла
    def _load_books(self):
        with open(self.filename, "r", encoding="windows-1252") as file:
            reader = csv.reader(file, delimiter=";")
            next(reader)  # Skip header / Пропуск заголовка
            for row in reader:
                if len(row) < 4:
                    continue
                downloads = 0
                if len(row) > 5:
                    try:
                        downloads = int(row[5])
                    except ValueError:
                        downloads = 0
                publisher = row[4] if len(row) > 4 else ""
                self.books.append(Book(row[1], row[2], row[3], publisher, downloads))

    # Task 1: count titles longer than 30 / Задача 1: количество названий длиннее 30
    def count_long_titles(self) -> int:
        return sum(1 for book in self.books if book.is_long_title())

    # Task 2: search by author with years 1991 and 1996 / Задача 2: поиск по автору (1991 и 1996)
    def search_by_author(self, author_query: str):
        query = author_query.lower()
        return [
            book for book in self.books
            if query in book.author.lower() and book.is_target_year()
        ]

    # Task 3: generate 20 random references to file / Задача 3: 20 случайных ссылок в файл
    def generate_references(self, out_filename: str = "result.txt", count: int = 20):
        sample = random.sample(self.books, min(count, len(self.books)))
        with open(out_filename, "w", encoding="utf-8") as out_file:
            for i, book in enumerate(sample, start=1):
                line = f"{i}. {book.reference()}\n"
                out_file.write(line)
                print(line.strip())

    # Extra 1: unique publishers / Допзадание 1: уникальные издательства
    def unique_publishers(self):
        return sorted({book.publisher for book in self.books if book.publisher})

    # Extra 2: top 20 popular books / Допзадание 2: 20 самых популярных книг
    def top_popular(self, limit: int = 20):
        return sorted(self.books, key=lambda book: book.downloads, reverse=True)[:limit]


# ============================================================
# PART 3: Currency XML parser / ЧАСТЬ 3: Парсер XML (currency.xml)
# ============================================================

class CurrencyParser:
    # Initializer / Инициализатор
    def __init__(self, filename: str):
        self.filename = filename
        self.names = []   # List of names / Список Name
        self.values = []  # List of values / Список Value
        self._parse_xml()

    # Parse XML into two lists / Парсинг XML в два списка
    def _parse_xml(self):
        tree = ET.parse(self.filename)
        root = tree.getroot()
        for valute in root.findall("Valute"):
            name_tag = valute.find("Name")
            value_tag = valute.find("Value")
            if name_tag is not None and value_tag is not None:
                self.names.append(name_tag.text)
                # Replace comma with dot and convert to float / Замена запятой на точку и перевод в float
                self.values.append(float(value_tag.text.replace(",", ".")))


# ============================================================
# PART 4: Main execution / ЧАСТЬ 4: Запуск программы
# ============================================================

if __name__ == "__main__":
    # CSV tasks / Задачи CSV
    catalog = BookCatalog("books-en.csv")

    print(f"Titles longer than 30 characters: {catalog.count_long_titles()}")

    author_input = input("Enter author name (e.g., King, Rowling): ")
    found_books = catalog.search_by_author(author_input)
    if found_books:
        for book in found_books:
            print(f"Found: {book.title} | Author: {book.author} | Year: {book.year}")
    else:
        print("No books found / Книги не найдены")

    print("\n--- 20 Bibliographic References ---")
    catalog.generate_references("result.txt", 20)

    publishers = catalog.unique_publishers()
    print(f"\nUnique publishers count: {len(publishers)}")
    for pub in publishers:
        print(f"- {pub}")

    print("\n--- Top 20 Popular Books ---")
    for i, book in enumerate(catalog.top_popular(20), start=1):
        print(f"{i}. {book.title} | {book.author} | Downloads: {book.downloads}")

    # XML task / Задача XML
    print("\n--- Currency XML (Two Lists) ---")
    currency = CurrencyParser("currency.xml")
    print(f"Total currencies: {len(currency.names)}")
    print("Names list:", currency.names)
    print("Values list:", currency.values)