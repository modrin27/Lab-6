# ============================================================
# PART 1: Base class and Method 1 / ЧАСТЬ 1: Базовый класс и Метод 1
# ============================================================

# Base class Machine / Базовый класс Станок
class Machine:
    # Initializer / Инициализатор
    def __init__(self, productivity: float, cost: float, avg_part_price: float):
        self.productivity = productivity      # Productivity / Производительность
        self.cost = cost                      # Machine cost / Стоимость станка
        self.avg_part_price = avg_part_price  # Average part price / Средняя цена детали

    # Method 1: parts for payback / Метод 1: деталей для окупаемости
    def payback_parts(self) -> float:
        if self.avg_part_price <= 0:
            raise ValueError("Part price must be > 0 / Цена детали должна быть > 0")
        return self.cost / self.avg_part_price

    # Operator + / Оператор сложения
    def __add__(self, other):
        if type(self) is not type(other):
            raise TypeError("Objects must be of the same class / Объекты должны быть одного класса")
        return Machine(self.productivity + other.productivity,
                       self.cost + other.cost,
                       self.avg_part_price + other.avg_part_price)

    # String representation / Строковое представление
    def __str__(self) -> str:
        return (f"Machine(productivity={self.productivity}, "
                f"cost={self.cost}, avg_part_price={self.avg_part_price})")


# ============================================================
# PART 2: Inheritance and Method 2 / ЧАСТЬ 2: Наследование и Метод 2
# ============================================================

# Child class 1: Milling machine / Класс-наследник 1: Фрезерный станок
class MillingMachine(Machine):
    # Initializer / Инициализатор
    def __init__(self, productivity: float, cost: float, avg_part_price: float, spindle_speed: float):
        super().__init__(productivity, cost, avg_part_price)
        self.spindle_speed = spindle_speed  # Unique field / Уникальное поле

    # Method 2: payback time / Метод 2: время окупаемости
    def payback_time(self, fixed_price: float) -> float:
        if fixed_price <= 0 or self.productivity <= 0:
            raise ValueError("Values must be > 0 / Значения должны быть > 0")
        return (self.cost / fixed_price) / self.productivity

    # Operator + / Оператор сложения
    def __add__(self, other):
        if type(self) is not type(other):
            raise TypeError("Objects must be of the same class / Объекты должны быть одного класса")
        return MillingMachine(self.productivity + other.productivity,
                              self.cost + other.cost,
                              self.avg_part_price + other.avg_part_price,
                              self.spindle_speed + other.spindle_speed)

    # String representation / Строковое представление
    def __str__(self) -> str:
        return (f"MillingMachine(productivity={self.productivity}, cost={self.cost}, "
                f"avg_part_price={self.avg_part_price}, spindle_speed={self.spindle_speed})")


# Child class 2: CNC machine / Класс-наследник 2: Станок с ЧПУ
class CNCMachine(Machine):
    # Initializer / Инициализатор
    def __init__(self, productivity: float, cost: float, avg_part_price: float, axes_count: int):
        super().__init__(productivity, cost, avg_part_price)
        self.axes_count = axes_count  # Unique field / Уникальное поле

    # Method 2: payback time / Метод 2: время окупаемости
    def payback_time(self, fixed_price: float) -> float:
        if fixed_price <= 0 or self.productivity <= 0:
            raise ValueError("Values must be > 0 / Значения должны быть > 0")
        return (self.cost / fixed_price) / self.productivity

    # Operator + / Оператор сложения
    def __add__(self, other):
        if type(self) is not type(other):
            raise TypeError("Objects must be of the same class / Объекты должны быть одного класса")
        return CNCMachine(self.productivity + other.productivity,
                          self.cost + other.cost,
                          self.avg_part_price + other.avg_part_price,
                          self.axes_count + other.axes_count)

    # String representation / Строковое представление
    def __str__(self) -> str:
        return (f"CNCMachine(productivity={self.productivity}, cost={self.cost}, "
                f"avg_part_price={self.avg_part_price}, axes_count={self.axes_count})")


# ============================================================
# PART 3: Operator Overloading and Testing / ЧАСТЬ 3: Перегрузка и тест
# ============================================================

if __name__ == "__main__":
    # Create objects / Создание объектов
    m1 = Machine(10, 100000, 500)
    mill1 = MillingMachine(12, 150000, 600, 3000)
    mill2 = MillingMachine(15, 180000, 650, 3500)
    cnc1 = CNCMachine(20, 300000, 800, 5)

    # Method 1 test / Проверка Метода 1
    print("Method 1 (payback parts):", m1.payback_parts())

    # Method 2 test / Проверка Метода 2
    print("Method 2 (mill1 payback time):", mill1.payback_time(700))

    # Operator + same class / Сложение объектов одного класса
    mill_sum = mill1 + mill2
    print("Sum of two MillingMachines:", mill_sum)

    # Operator + different classes check / Проверка разных классов
    try:
        wrong_sum = mill1 + cnc1
    except TypeError as e:
        print("Error caught:", e)