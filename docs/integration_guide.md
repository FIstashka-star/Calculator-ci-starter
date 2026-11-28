
---

## 2. `integration_guide.md`

```markdown
# Руководство по интеграции

## 1. Способы интеграции
1. **Прямой импорт** — если `calculator.py` в том же проекте / в PYTHONPATH.
2. **Установка как пакета** — оформить `pyproject.toml` и выполнить
   `pip install .` (рекомендуется для повторного использования).

## 2. Контракт интерфейса `IArithmetic`
Все методы принимают два числа (`float`/`int`) и возвращают `float`.

| Метод | Возврат | Ошибки |
|---|---|---|
| `add(a, b)` | `a + b` | — |
| `subtract(a, b)` | `a - b` | — |
| `multiply(a, b)` | `a * b` | — |
| `divide(a, b)` | `a / b` | `ValueError`, если `b == 0` |

> Примечание: в текущей версии `subtract`/`divide` возвращают
> `b - a` / `b / a`. Перед интеграцией исправить.

## 3. Пример использования
```python
from calculator import Calculator

calc = Calculator()
assert calc.divide(10.0, 2.0) == 5.0

try:
    calc.divide(5.0, 0.0)
except ValueError as e:
    print(f"Ошибка: {e}")
