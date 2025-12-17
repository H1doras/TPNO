from orm.custom_orm import SQLite3ORM

def get_history(telegram_id):
    with SQLite3ORM('orm/example.db') as db:
        data = db.select(table_name='history', where={'user_id': telegram_id})
        if data:
            return data
        else:
            return False