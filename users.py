from orm.custom_orm import SQLite3ORM

# Метод для создания нового пользователя
def create(username, first_name, last_name, telegram_id):
    with SQLite3ORM('orm/example.db') as db:
        data = db.select(table_name='users', where={'telegram_id': telegram_id})
        if not data:
            db.insert(
                table_name='users',
                data={
                    'telegram_id': telegram_id,
                    'username': username,
                    'first_name': first_name,
                    'last_name': last_name,
                }
            )