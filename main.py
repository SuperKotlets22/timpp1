print("Запуск программы...")
from dataaccess import IncidentDatabase
from service import IncidentService
from console_ui import ConsoleUI

# Настройки подключения к вашей БД PostgreSQL
DB_CONFIG = {
    "host": "127.0.0.1",
    "port": "5432",
    "database": "publicsafe_db",
    "user": "postgres",
    "password": "your_password" # Ваш пароль от БД
}

if __name__ == "__main__":
    # 1. Поднимаем базу данных (Data Access Layer)
    db = IncidentDatabase(DB_CONFIG)
    
    # 2. Поднимаем бизнес-логику и передаем ей базу (Business Logic Layer)
    service = IncidentService(db)
    
    # 3. Поднимаем интерфейс и передаем ему логику (Presentation Layer)
    ui = ConsoleUI(service)
    
    # 4. Запускаем
    ui.show_menu()