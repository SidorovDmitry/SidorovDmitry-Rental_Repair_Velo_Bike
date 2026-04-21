# check_tables.py
from app.db.session import engine
from sqlalchemy import inspect


def main():
    inspector = inspect(engine)
    tables = inspector.get_table_names()

    print("Таблицы в базе данных:", tables)

    if not tables:
        print("\n❌ Таблицы не найдены! Примените миграции:")
        print("alembic upgrade head")
        return

    for table in tables:
        print(f"\n📊 Структура таблицы {table}:")
        columns = inspector.get_columns(table)
        for col in columns:
            print(f"  • {col['name']}: {col['type']}")


if __name__ == "__main__":
    main()