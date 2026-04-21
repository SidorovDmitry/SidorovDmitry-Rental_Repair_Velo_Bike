# init_db_simple.py
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent))

from app.db.session import SessionLocal
from app.crud.user import user_crud
from app.crud.location import location_crud
from app.crud.bike import bike_crud
from app.schemas.user import UserCreate
from app.schemas.location import LocationCreate
from app.schemas.bike import BikeCreate
from app.models import User, Bike, Location
from sqlalchemy import inspect, text


def check_connection():
    """Проверяем подключение к БД"""
    try:
        from app.db.session import engine
        from app.core.config import settings
        print(f"Подключение к: {settings.DATABASE_URL}")
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        print("✅ Подключение к БД успешно")
        return True
    except Exception as e:
        print(f"❌ Ошибка подключения: {e}")
        return False


def init_db():
    """Инициализация базы данных"""
    print("=" * 50)
    print("ИНИЦИАЛИЗАЦИЯ БАЗЫ ДАННЫХ")
    print("=" * 50)

    if not check_connection():
        return

    db = SessionLocal()
    try:
        # Проверяем, есть ли таблицы
        inspector = inspect(db.bind)
        tables = inspector.get_table_names()

        if not tables:
            print("❌ Таблицы не найдены. Сначала примените миграции:")
            print("   alembic upgrade head")
            return

        print(f"✅ Найдены таблицы: {', '.join(tables)}")

        # Проверяем, есть ли данные
        if db.query(User).first():
            print("✅ Данные уже существуют")
            print(f"   Пользователей: {db.query(User).count()}")
            print(f"   Локаций: {db.query(Location).count()}")
            print(f"   Велосипедов: {db.query(Bike).count()}")
            return

        print("\n📝 Создание тестовых данных...")

        # Создаем админа
        admin = user_crud.create(db, obj_in=UserCreate(
            email='admin@example.com',
            password='admin123',
            full_name='Admin User'
        ))
        admin.is_admin = True
        db.add(admin)
        print(f"  ✓ Админ: {admin.email} / admin123")

        # Создаем пользователя
        user = user_crud.create(db, obj_in=UserCreate(
            email='user@example.com',
            password='user123',
            full_name='Test User'
        ))
        print(f"  ✓ Пользователь: {user.email} / user123")

        # Создаем локации
        loc1 = location_crud.create(db, obj_in=LocationCreate(
            name='Центр',
            address='ул. Ленина, 1',
            latitude=55.7558,
            longitude=37.6173
        ))

        loc2 = location_crud.create(db, obj_in=LocationCreate(
            name='Парк',
            address='ул. Парковая, 10',
            latitude=55.7158,
            longitude=37.6073
        ))
        print(f"  ✓ Локации: {loc1.name}, {loc2.name}")

        # Создаем велосипеды
        bike1 = bike_crud.create(db, obj_in=BikeCreate(
            model='GT Aggressor',
            type='mountain',
            location_id=loc1.id
        ))

        bike2 = bike_crud.create(db, obj_in=BikeCreate(
            model='Merida Crossway',
            type='city',
            location_id=loc2.id
        ))
        print(f"  ✓ Велосипеды: {bike1.model}, {bike2.model}")

        db.commit()

        print("\n✅ База данных инициализирована!")
        print("\n📊 Статистика:")
        print(f"  Пользователей: {db.query(User).count()}")
        print(f"  Локаций: {db.query(Location).count()}")
        print(f"  Велосипедов: {db.query(Bike).count()}")

    except Exception as e:
        print(f"❌ Ошибка: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    init_db()

    print("\n" + "=" * 50)
    print("ГОТОВО К ЗАПУСКУ!")
    print("=" * 50)
    print("\nЗапустите сервер:")
    print("  uvicorn app.main:app --reload")
    print("\nДокументация API:")
    print("  http://localhost:8000/api/docs")
    print("\nТестовые пользователи:")
    print("  Админ: admin@example.com / admin123")
    print("  Юзер: user@example.com / user123")