# Python QA Automation - Course Project

This repository is a fork of [RbBobby/aqa_tests_starter](https://github.com/RbBobby/aqa_tests_starter), an instructor-led automation project. I use it to practise contributing to a shared test framework through Git, pull requests, code review and incremental test coverage.

## My contributions - Julia Sidorova

These **9 pull requests** were authored by me and merged into the upstream project ([filtered upstream list](https://github.com/RbBobby/aqa_tests_starter/pulls?q=is%3Apr+is%3Amerged+author%3AJulSid58)):

| Contribution | Evidence |
| --- | --- |
| API services, HTTP client, fixtures, product checks and Allure reporting | [PR #2](https://github.com/RbBobby/aqa_tests_starter/pull/2), [PR #3](https://github.com/RbBobby/aqa_tests_starter/pull/3) |
| User API tests and negative login scenarios | [PR #6](https://github.com/RbBobby/aqa_tests_starter/pull/6) |
| Pydantic models and product response validation | [PR #7](https://github.com/RbBobby/aqa_tests_starter/pull/7) |
| GitHub Actions CI workflow additions and improvements | [PR #8](https://github.com/RbBobby/aqa_tests_starter/pull/8), [PR #9](https://github.com/RbBobby/aqa_tests_starter/pull/9) |
| Selenium product search and CI configuration | [PR #10](https://github.com/RbBobby/aqa_tests_starter/pull/10) |
| Playwright Page Objects, search tests and Selenium Edge support | [PR #11](https://github.com/RbBobby/aqa_tests_starter/pull/11) |
| Duplicate detection algorithms and expanded UI search tests | [PR #12](https://github.com/RbBobby/aqa_tests_starter/pull/12) |

These are contributions to a collaborative course codebase, not a claim that I wrote the entire repository. See my [independent QA portfolio](https://github.com/JulSid58/qa-automation-portfolio) for additional practical projects.

**Stack:** Python, pytest, requests, Pydantic, Selenium, Playwright, Allure, Git.

## Quick start

Install the dependencies from the repository root in a virtual environment. Browser and API tests use the public training site Automation Exercise and require network access. Refer to the original course instructions below for exact setup, browser support and reports.

---

## Original course documentation

# API Tests

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Запуск тестов

Запускайте команды из корня проекта с активированным виртуальным окружением:

```bash
python -m pytest --alluredir=allure-results --clean-alluredir
```

Тесты обращаются к внешнему API automationexercise.com и требуют доступа к сети.
Параметр `--alluredir` сохраняет результаты в `allure-results/`, а
`--clean-alluredir` очищает предыдущие результаты перед запуском.

Для запуска только smoke-тестов:

```bash
python -m pytest -m smoke
```

## Модели ответов

Для проверки структуры ответа брендов используется Pydantic 2. Метод
`BrandsService.get_brands()` возвращает `BrandsResponse`: поля доступны через
`result.responseCode`, `result.brands` и `result.brands[0].brand`.
Сервис товаров пока возвращает HTTP-объект `Response`.

Проверки моделей без обращения к сети:

```bash
python -m pytest tests/tests_api/test_brand_models.py -v
```

## Просмотр отчёта Allure

`allure-pytest` установлен вместе с Python-зависимостями. Для просмотра HTML-отчёта
дополнительно установите Allure CLI по [официальной инструкции](https://allurereport.org/docs/pytest/).
Проверьте установку командой `allure --version`, затем после запуска тестов выполните:

```bash
allure serve allure-results
```

Команда сформирует отчёт и откроет его в браузере. Чтобы сохранить HTML-отчёт:

```bash
allure generate allure-results --clean -o allure-report
```

Папки `allure-results/` и `allure-report/` исключены из Git.
