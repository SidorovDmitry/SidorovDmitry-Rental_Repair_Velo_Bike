# init_db_final.py
import sys
from pathlib import Path

# Добавляем путь к проекту
sys.path.append(str(Path(__file__).parent))

from app.db.session import SessionLocal
from app.core.config import settings
from app.models import User, Bike, Location
from sqlalchemy import inspect, text

print("=" * 50)
print("ИНИЦИАЛИЗАЦИЯ БАЗЫ ДАННЫХ")
print("=" * 50)
print(f"БД: {settings.DATABASE_URL}")


def hash_password(password: str):
    """Простое хеширование пароля (для теста)"""
    from passlib.context import CryptContext
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    return pwd_context.hash(password)


def init_db():
    db = SessionLocal()
    try:
        # Проверяем подключение
        inspector = inspect(db.bind)
        tables = inspector.get_table_names()

        if not tables:
            print("❌ Таблицы не найдены. Сначала примените миграции:")
            print("   alembic upgrade head")
            return

        print(f"✅ Найдены таблицы: {', '.join(tables)}")

        # Проверяем наличие пользователей
        if db.query(User).first():
            print("✅ Данные уже существуют")
            print(f"   Пользователей: {db.query(User).count()}")
            print(f"   Локаций: {db.query(Location).count()}")
            print(f"   Велосипедов: {db.query(Bike).count()}")
            return

        print("\n📝 Создание тестовых данных...")

        # Создаем пользователей напрямую через SQLAlchemy
        from sqlalchemy import insert

        # Создаем админа
        admin_pass = hash_password("admin123")
        admin = User(
            email="admin@example.com",
            hashed_password=admin_pass,
            full_name="Admin User",
            phone="+79991234567",
            is_active=True,
            is_admin=True
        )
        db.add(admin)

        # Создаем обычного пользователя
        user_pass = hash_password("user123")
        user = User(
            email="user@example.com",
            hashed_password=user_pass,
            full_name="Test User",
            phone="+79997654321",
            is_active=True,
            is_admin=False
        )
        db.add(user)

        db.flush()  # Чтобы получить ID

        print("  ✓ Пользователи созданы")

        # Создаем локации
        loc1 = Location(
            name="Центр",
            address="ул. Ленина, 1",
            latitude=55.7558,
            longitude=37.6173
        )
        db.add(loc1)

        loc2 = Location(
            name="Парк",
            address="ул. Парковая, 10",
            latitude=55.7158,
            longitude=37.6073
        )
        db.add(loc2)

        db.flush()
        print("  ✓ Локации созданы")

        # Создаем велосипеды
        from app.models.bike import BikeStatus

        bike1 = Bike(
            model="GT Aggressor",
            type="mountain",
            status=BikeStatus.AVAILABLE,
            location_id=loc1.id
        )
        db.add(bike1)

        bike2 = Bike(
            model="Merida Crossway",
            type="city",
            status=BikeStatus.AVAILABLE,
            location_id=loc2.id
        )
        db.add(bike2)

        print("  ✓ Велосипеды созданы")

        db.commit()

        print("\n✅ База данных инициализирована!")
        print("\n📊 Статистика:")
        print(f"  Пользователей: {db.query(User).count()}")
        print(f"  Локаций: {db.query(Location).count()}")
        print(f"  Велосипедов: {db.query(Bike).count()}")

        print("\n🔑 Тестовые учетные записи:")
        print("  Админ: admin@example.com / admin123")
        print("  Пользователь: user@example.com / user123")

    except Exception as e:
        print(f"❌ Ошибка: {e}")
        import traceback
        traceback.print_exc()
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