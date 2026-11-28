
---

## 3. `deployment_plan.md`

```markdown
# План развёртывания

## 1. Целевые среды
| Среда | Назначение |
|---|---|
| Рабочая станция | Локальная разработка и запуск тестов |
| GitHub Actions Runner | CI: pytest + mypy при push/PR |
| Целевое приложение | Использование библиотеки как зависимости |

## 2. Пошаговое развёртывание (dev/CI)
1. `git clone https://github.com/FIstashka-star/Calculator-ci-starter.git`
2. `python -m venv .venv && source .venv/bin/activate`
3. `pip install -r requirements.txt`
4. `python -m pytest test_calculator.py -q`
5. `mypy calculator.py`

## 3. Публикация в целевом приложении
1. Оформить `pyproject.toml` (name, version, packages).
2. `python -m build` → получить `.whl` и `.tar.gz`.
3. `pip install dist/calculator-<version>-py3-none-any.whl`
4. Добавить `calculator` в `requirements.txt` целевого проекта.

## 4. Проверка работоспособности (smoke test)
```python
from calculator import Calculator
c = Calculator()
assert c.add(1, 2) == 3
assert c.multiply(2, 3) == 6
print("OK")
