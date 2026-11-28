# Техническое описание архитектуры системы Calculator

## 1. Назначение и границы
Calculator — Python-библиотека базовых арифметических операций
(сложение, вычитание, умножение, деление) с обработкой деления на ноль.
Система не имеет пользовательского интерфейса; используется как
зависимость в других приложениях. Границы: только вычисления и
валидация входных данных.

## 2. Выбор архитектуры и обоснование
Выбрана **монолитная библиотечная архитектура** с отдельным
**CI-контуром качества**. Обоснование:
- единственная ответственность (арифметика), малый объём кода;
- нет сетевого взаимодействия и распределённых состояний;
- простота тестирования, версионирования и повторного использования;
- CI-контур (pytest + mypy) обеспечивает контроль качества без
  усложнения самой библиотеки.

## 3. Компоненты системы

| Компонент | Ответственность | Предоставляет | Зависит от |
|---|---|---|---|
| Calculator (`calculator.py`) | Реализация операций add/subtract/multiply/divide, валидация деления на ноль | Интерфейс `IArithmetic` (4 метода) | — |
| Test Suite (`test_calculator.py`) | Проверка всех методов, граничных случаев, параметризованные тесты | — | Calculator, pytest |
| Static Analyzer (mypy) | Проверка типовых аннотаций | — | Calculator, mypy |
| CI Pipeline (`.github/workflows/*.yml`) | Оркестрация тестов и статического анализа при push/PR | Статус проверки (pass/fail) | Test Suite, mypy, requirements.txt |
| Dependency Manifest (`requirements.txt`) | Фиксация версий dev-зависимостей | Список пакетов | — |

## 4. Диаграмма компонентов (UML)

```plantuml
@startuml
title Компонентная диаграмма Calculator

skinparam componentStyle rectangle

component [Calculator\ncalculator.py] as Calc {
  portout P1
}

component [Test Suite\ntest_calculator.py] as Tests
component [Static Analyzer\nmypy] as Mypy
component [CI Pipeline\nGitHub Actions] as CI
component [Requirements\nrequirements.txt] as Req

Tests ..> Calc : <<use>> IArithmetic
Mypy  ..> Calc : <<use>> IArithmetic
Tests ..> Req  : <<use>> pytest
Mypy  ..> Req  : <<use>> mypy
CI    ..> Tests : <<trigger>>
CI    ..> Mypy  : <<trigger>>

@enduml
