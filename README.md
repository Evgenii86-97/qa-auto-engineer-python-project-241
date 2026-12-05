# Вычислитель отличий (QA Python)

[![Quality Gate Status](https://sonarcloud.io/api/project_badges/measure?project=Evgenii86-97_qa-auto-engineer-python-project-241&metric=alert_status)](https://sonarcloud.io/summary/new_code?id=Evgenii86-97_qa-auto-engineer-python-project-241)
[![Test Coverage](https://sonarcloud.io/api/project_badges/measure?project=Evgenii86-97_qa-auto-engineer-python-project-241&metric=coverage)](https://sonarcloud.io/summary/new_code?id=Evgenii86-97_qa-auto-engineer-python-project-241)
[![hexlet-check](https://github.com/Evgenii86-97/qa-auto-engineer-python-project-241/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/Evgenii86-97/qa-auto-engineer-python-project-241/actions)
[![CI](https://github.com/Evgenii86-97/qa-auto-engineer-python-project-241/actions/workflows/ci.yml/badge.svg)](https://github.com/Evgenii86-97/qa-auto-engineer-python-project-241/actions/workflows/ci.yml)

Консольная утилита для сравнения двух плоских конфигурационных файлов JSON и YAML. Результат сравнения выводится в формате stylish. Проект включает автоматические тесты на pytest, проверку качества кода с помощью Ruff и контроль покрытия тестами через GitHub Actions.

Учебный проект Хекслета: https://ru.hexlet.io/programs/qa-auto-engineer-python
Как это должно работать: https://asciinema.org/a/Pe6QypnLEmFWssNAjCOJN1iii

## Стек

- Python
- PyYAML
- pytest
- pytest-cov
- Ruff

## Установка

```bash
git clone https://github.com/Evgenii86-97/qa-auto-engineer-python-project-241.git
cd qa-auto-engineer-python-project-241
uv sync
```

## Использование

Сравнение двух JSON-файлов:

```bash
uv run gendiff file1.json file2.json
```

Сравнение двух YAML-файлов:

```bash
uv run gendiff file1.yml file2.yml
```

Поддерживаются расширения `.yml` и `.yaml`.

По умолчанию результат выводится в формате `stylish`. При необходимости формат можно указать явно:

```bash
uv run gendiff -f stylish file1.yml file2.yml
```

Пример результата сравнения:

```text
{
  - follow: false
    host: hexlet.io
  - proxy: 123.234.53.22
  - timeout: 50
  + timeout: 20
  + verbose: true
}
```

---

## Проверка проекта

Для проверки проекта используются следующие команды:

```bash
make test
make lint
make test-coverage
make check
```


<details>
<summary>Автоматические тесты Хекслета</summary>

Тесты запускаются на каждый коммит. За запуск отвечает файл `.github/workflows/hexlet-check.yml` — не удаляйте и не переименовывайте ни его, ни репозиторий.

</details>

## О Хекслете

[Хекслет](https://ru.hexlet.io/) — школа программирования: авторские программы обучения с практикой, поддержкой наставников и реальными проектами, которые остаются в резюме. Этот репозиторий — один из таких проектов.

gendiff находит различия между двумя плоскими JSON-файлами и выводит их в формате со знаками + и -. Ключи отсортированы по алфавиту. Главная публичная функция библиотеки generate_diff() возвращает строку с разницей.
https://asciinema.org/a/EjCnp1WllAabj1X2

gendiff поддерживает YAML-файлы наравне с JSON. Реализован форматер stylish по умолчанию.
https://asciinema.org/a/5MFjL7aT3g45FDtZ

gendiff --format plain выводит разницу в текстовом формате.
https://asciinema.org/a/JvOZGgvq1k3jsen2

Все три формата работают: stylish (по умолчанию), plain, json.
https://asciinema.org/a/dC7QDCPJqVw3oEwh
