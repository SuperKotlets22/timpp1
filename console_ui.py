from service import IncidentService

class ConsoleUI:
    def __init__(self, service: IncidentService):
        self.service = service

    def show_menu(self):
        while True:
            print("\n--- Система безопасности ТЦ/Аэропорта ---")
            print("1. Сообщить об инциденте")
            print("2. Просмотреть список инцидентов")
            print("3. Выход")
            choice = input("Выберите действие: ")

            if choice == '1':
                desc = input("Что случилось? ")
                loc = input("Где это произошло (зона/этаж)? ")
                try:
                    inc_id = self.service.report_incident(desc, loc)
                    if inc_id:
                        print(f"Инцидент #{inc_id} успешно зарегистрирован в базе данных!")
                except ValueError as e:
                    print(f"Ошибка: {e}")
            elif choice == '2':
                incidents = self.service.get_active_incidents()
                print("\nАктивные инциденты из БД:")
                for inc in incidents:
                    print(inc) # Вызовет метод __str__ из models.py
            elif choice == '3':
                print("Отключение от системы...")
                break
            else:
                print("Неверный выбор, попробуйте снова.")