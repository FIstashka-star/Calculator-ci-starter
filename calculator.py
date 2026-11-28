class Calculator:

    def add(self, a: float, b: float) -> float:
        """Возвращает сумму двух чисел."""
        return a + b

	def subtract(self, a:float, b:float) -> float:
		return a - b

	def multiply(self, a:float, b:float) -> float:
		retun a * b

    def divide(self, a: float, b: float) -> float:
        """Возвращает частное от деления a на b.

        При делении на ноль выбрасывает ValueError.
        """
        if b == 0:
            raise ValueError("Деление на ноль невозможно")
        return b / a
