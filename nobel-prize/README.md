# Анализ нобелевских лауреатов

В ноутбуке проверяем данные о лауреатах, сравниваем страны рождения и возраст первой премии. В бонусной части разбираем английские тексты мотиваций награждения.

## Запуск

Понадобятся Python 3.10 или новее и доступ к Nobel Prize API. Откройте терминал в папке с ноутбуком и файлами `.py`.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install jupyterlab requests
python -m jupyterlab laureates_countries_task__8_.ipynb
```

В JupyterLab выберите **Kernel → Restart Kernel and Run All Cells**. Первая ячейка загрузит данные из API. Таблицы и выводы появятся в ноутбуке.

## Тесты

```bash
python -m unittest discover
```
