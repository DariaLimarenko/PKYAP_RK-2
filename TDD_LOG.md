# Журнал TDD

Исходный репозиторий РК1: коммит `1b28be7caab42e84a01349ce12d55e15cc08f5eb`. Проверки выполнялись в Linux, Python 3.12.3, pytest 9.2.0.

## Исходное состояние — 5f2727f44955a4a38996dbffd95e759e34ad63ad

`python -m unittest discover -s regression -v`: **Ran 5 tests — OK**. Снята копия исходного вывода программы.

## Red — 50754050627d96da3a24a2d6b3e06f0d894bf6ac

До реализации функций выполнена команда `.venv/bin/python -m pytest -q tests/test_queries.py`:

```text
FFF                                                                      [100%]
FAILED tests/test_queries.py::test_query_g1 - AttributeError: module 'main' has no attribute 'query_g1'
FAILED tests/test_queries.py::test_query_g2 - AttributeError: module 'main' has no attribute 'query_g2'
FAILED tests/test_queries.py::test_query_g3 - AttributeError: module 'main' has no attribute 'query_g3'
3 failed in 0.02s
```

Строки ошибок выше приведены полностью; pytest в короткой сводке сокращал их многоточием.

## Green — dc5586573a2cc54ee7cc3780795f901c1c0b5e93

Выделены три функции и сохранён прежний интерфейс. `.venv/bin/python -m pytest -q tests/test_queries.py`: **3 passed in 0.01s**. `.venv/bin/python -m unittest discover -s regression -v`: **Ran 5 tests — OK**. `cmp` исходного и нового вывода завершился успешно.

## Refactor — 6dc925548042acf167df8c9649cf58128a411932

Упрощены вычисления, добавлены аннотации и документация. Повторный запуск pytest: **3 passed in 0.01s**; unittest: **Ran 5 tests — OK**. Исходная программа извлечена из коммита исходного состояния, её вывод сравнен с итоговым командой `cmp`: различий нет.