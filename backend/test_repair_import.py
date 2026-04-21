import sys
from pathlib import Path

print("=" * 50)
print("ТЕСТ ИМПОРТА REPAIR")
print("=" * 50)

# Добавляем путь к проекту
current_dir = Path.cwd()
if str(current_dir) not in sys.path:
    sys.path.insert(0, str(current_dir))
    print(f"✅ Добавлен путь: {current_dir}")

try:
    # Пробуем импортировать напрямую
    print("\n1. Прямой импорт из файла:")
    from app.schemas import repair
    print(f"   ✅ repair импортирован: {repair.__file__}")
    
    # Пробуем импортировать классы
    print("\n2. Импорт классов:")
    from app.schemas.repair import RepairCreate, RepairUpdate, RepairOut
    print(f"   ✅ RepairCreate: {RepairCreate}")
    print(f"   ✅ RepairUpdate: {RepairUpdate}")
    print(f"   ✅ RepairOut: {RepairOut}")
    
    # Проверяем через __init__.py
    print("\n3. Импорт через __init__.py:")
    from app.schemas import RepairCreate as RepairCreate2
    print(f"   ✅ RepairCreate через __init__: {RepairCreate2}")
    
    print("\n✅ ВСЕ ТЕСТЫ ПРОЙДЕНЫ!")
    
except ImportError as e:
    print(f"❌ Ошибка импорта: {e}")
    
    # Диагностика
    print("\n🔍 ДИАГНОСТИКА:")
    schemas_dir = Path("app/schemas")
    if schemas_dir.exists():
        print(f"   ✅ Директория schemas существует")
        py_files = list(schemas_dir.glob("*.py"))
        print(f"   📄 Файлы в schemas: {[f.name for f in py_files]}")
        
        repair_file = schemas_dir / "repair.py"
        if repair_file.exists():
            print(f"   ✅ repair.py существует")
            print(f"   📝 Размер файла: {repair_file.stat().st_size} байт")
            
            # Покажем первые несколько строк файла
            print("\nПервые 5 строк repair.py:")
            with open(repair_file, 'r', encoding='utf-8') as f:
                for i, line in enumerate(f):
                    if i < 5:
                        print(f"   {i+1}: {line.rstrip()}")
        else:
            print(f"   ❌ repair.py НЕ существует")
    else:
        print(f"   ❌ Директория schemas не существует")