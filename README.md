# ЛР8. Реализация конвейера непрерывной поставки

`final_price(amount)` считает итоговую сумму в целых рублях. При сумме
от 5000 рублей применяется скидка 5%. Нулевая и отрицательная суммы вызывают
`ValueError`.

## Локальная проверка

Из корня репозитория ЛР8 (или каталога `lab 8` в RPP):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
ruff check .
pytest
pip-audit -r requirements.txt
```

GitHub Actions ищет `.github/workflows/ci.yml` от корня репозитория. В отдельном
репозитории ЛР8 этот каталог лежит в корне. При push в `main` и при открытии или
обновлении pull request в `main` независимо выполняются задания `lint`,
`tests` и `audit`.

## Проверка правила для main

На GitHub в Settings → Rules → Rulesets правило `Main CI` требует pull request
и успешного прохождения всех трёх заданий. Неиспользуемый импорт даёт ошибку
линтера F401. Порог в 6000 вместо 5000 даёт ошибки тестов на границе скидки.
