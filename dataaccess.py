import psycopg2
from psycopg2 import Error
from models import Incident

class IncidentDatabase:
    def __init__(self, config):
        self.config = config
        self._init_db()

    def _get_connection(self):
        return psycopg2.connect(**self.config)

    def _init_db(self):
        create_table_query = """
        CREATE TABLE IF NOT EXISTS incidents (
            id SERIAL PRIMARY KEY,
            description TEXT NOT NULL,
            location VARCHAR(100) NOT NULL,
            status VARCHAR(50) NOT NULL
        );
        """
        try:
            with self._get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(create_table_query)
                conn.commit()
        except Error as e:
            print(f"Ошибка инициализации БД: {e}")

    def save(self, description, location, status):
        insert_query = """
        INSERT INTO incidents (description, location, status) 
        VALUES (%s, %s, %s) RETURNING id;
        """
        try:
            with self._get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(insert_query, (description, location, status))
                    incident_id = cursor.fetchone()[0]
                conn.commit()
                return incident_id
        except Error as e:
            print(f"Ошибка сохранения в БД: {e}")
            return None

    def get_all(self):
        select_query = "SELECT id, description, location, status FROM incidents ORDER BY id DESC;"
        try:
            with self._get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(select_query)
                    records = cursor.fetchall()
                    # Возвращаем список объектов Incident (из models.py)
                    return [Incident(row[0], row[1], row[2], row[3]) for row in records]
        except Error as e:
            print(f"Ошибка чтения из БД: {e}")
            return []