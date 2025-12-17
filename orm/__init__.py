# orm/__init__.py

from .custom_orm import SQLite3ORM

# Простыми словами - экспорт данных
# К примеру, если мы находимся в не пакета orm, на файле main.py и пытаемся импортировать class SQLite3ORM из файла custom_orm.py
# То нам не нужно напрямую импортировать как from orm.custom_orm import SQLite3ORM

