from dataaccess import IncidentDatabase

class IncidentService:
    def __init__(self, db: IncidentDatabase):
        self.db = db

    def report_incident(self, description, location):
        # Бизнес-логика: проверка на пустые поля
        if not description or not location:
            raise ValueError("Описание и локация обязательны для заполнения!")
        
        # Назначаем начальный статус
        status = "ВНИМАНИЕ: ТРЕБУЕТСЯ ПРОВЕРКА"
        
        # Передаем в слой БД
        return self.db.save(description, location, status)

    def get_active_incidents(self):
        return self.db.get_all()